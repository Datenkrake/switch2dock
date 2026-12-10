"""Linear-elastic FEA of the USB dock's clamp parts under the clamp screw's force.

Meshes a STEP part with gmsh (quadratic tets), loads it with the screw force,
and supports it on the desk with one-sided springs (contact by active set:
a face that lifts off the desk carries nothing). Contact faces stick (friction).

Usage: fea/bin/python clamp_fea.py <case> [force_N]
Cases: v6 (the C with the ear's screw), v7top, v7jaw (the two-part clamp).
"""
import sys, json
import numpy as np
import gmsh, meshio
from skfem import (MeshTet, ElementTetP2, ElementVector, Basis, FacetBasis,
                   BilinearForm, LinearForm, Functional, asm, solve)
from skfem.helpers import dot, sym_grad, ddot, trace, eye
from skfem.models.elasticity import linear_elasticity, lame_parameters

D = "/home/seba/kDrive/Krake/switch-dock/designs/fea/"
E, NU = 2400.0, 0.35          # MPa: PHA, printed solid (colorFabb allPHA ~2.4-3 GPa)
KN = 2.0e4                    # N/mm^3: desk as stiff springs (normal)
KT = 2.0e3                    # N/mm^3: sticking friction (tangential)

def near(a, b, t=0.05): return np.abs(a - b) < t

CASES = {
    # load: (kind, axis xy, radius, zmin, zmax, direction)
    # contacts: list of (name, test(x) on facet centroids, outward normal, stick)
    "v6": dict(step="v6-dock.step", h=2.0,
        load=dict(axis=(14.0, 9.0), r=2.35, z=(0.0, 4.2), dir=(0, 0, 1)),
        contacts=[
            ("tray+ear on desk top", lambda c: near(c[2], 0.0) & (c[1] > 0.0), (0, 0, -1), True),
            ("jaw under desk", lambda c: near(c[2], -29.25) & (c[1] > 0.0), (0, 0, 1), True),
            ("spine at desk edge", lambda c: near(c[1], 0.0) & (c[2] < 0.0) & (c[2] > -29.25), (0, 1, 0), False),
        ],
        tip=(0.0, 20.0, -29.25)),
    "v7top": dict(step="v7-top.step", h=2.0,
        load=dict(axis=(-4.0, -4.5), annulus=(1.75, 3.05), zf=3.25, dir=(0, 0, -1)),
        contacts=[
            ("tray on desk top", lambda c: near(c[2], 0.0) & (c[1] > 0.0), (0, 0, -1), True),
            ("post at desk edge", lambda c: near(c[1], 0.0) & (c[2] < 0.0) & (c[2] > -12.0), (0, 1, 0), False),
        ],
        tip=(0.0, 13.0, 0.0)),
    "v7jaw": dict(step="v7-jaw.step", h=1.2,
        load=dict(axis=(-4.0, -4.5), r=2.35, z=(-32.25, -28.05), dir=(0, 0, 1)),
        contacts=[
            ("jaw under desk", lambda c: near(c[2], -29.25) & (c[1] > 0.0), (0, 0, 1), True),
            ("post at desk edge", lambda c: near(c[1], 0.0) & (c[2] < -13.5) & (c[2] > -29.25), (0, 1, 0), False),
        ],
        tip=(0.0, 20.0, -29.25)),
}
# v7b: the same parts with a 1 mm relief groove in the inner desk corners
CASES["v7btop"] = dict(CASES["v7top"], step="v7b-top.step")
CASES["v7bjaw"] = dict(CASES["v7jaw"], step="v7b-jaw.step")

def mesh_step(path, h):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(path); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", h)
    gmsh.option.setNumber("Mesh.MeshSizeMin", h / 3)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 12)
    gmsh.model.mesh.generate(3)
    out = path.replace(".step", ".msh"); gmsh.write(out); gmsh.finalize()
    m = meshio.read(out)
    tets = np.vstack([c.data for c in m.cells if c.type == "tetra"])
    used = np.unique(tets); remap = -np.ones(len(m.points), int); remap[used] = np.arange(len(used))
    return MeshTet(m.points[used].T.copy(), remap[tets].T.copy())

def run(case, F):
    c = CASES[case]
    m = mesh_step(D + c["step"], c["h"])
    e = ElementVector(ElementTetP2())
    ib = Basis(m, e, intorder=2)
    lam, mu = lame_parameters(E, NU)
    K = asm(linear_elasticity(lam, mu), ib)

    # load facets
    L = c["load"]; mid = m.p[:, m.facets].mean(axis=1)
    bnd = np.zeros(m.facets.shape[1], bool); bnd[m.boundary_facets()] = True
    r = np.hypot(mid[0] - L["axis"][0], mid[1] - L["axis"][1])
    if "annulus" in L:
        lf = bnd & near(mid[2], L["zf"]) & (r > L["annulus"][0]) & (r < L["annulus"][1])
    else:
        lf = bnd & near(r, L["r"], 0.15) & (mid[2] > L["z"][0]) & (mid[2] < L["z"][1])
    lf = np.nonzero(lf)[0]
    fbL = FacetBasis(m, e, facets=lf, intorder=2)
    A = Functional(lambda w: 1.0 + 0 * w.x[0]).assemble(fbL)
    t = np.array(L["dir"], float) * F / A
    f = LinearForm(lambda v, w: t[0] * v[0] + t[1] * v[1] + t[2] * v[2]).assemble(fbL)

    # contact candidates
    groups = []
    for name, test, n, stick in c["contacts"]:
        fc = np.nonzero(bnd & test(mid))[0]
        groups.append(dict(name=name, facets=fc, n=np.array(n, float), stick=stick, active=np.ones(len(fc), bool)))

    def spring(n, stick):
        kt = KT if stick else KT * 1e-3
        @BilinearForm
        def form(u, v, w):
            un = u[0] * n[0] + u[1] * n[1] + u[2] * n[2]
            vn = v[0] * n[0] + v[1] * n[1] + v[2] * n[2]
            return KN * un * vn + kt * (dot(u, v) - un * vn)
        return form

    for it in range(30):
        Ks = K.copy()
        for g in groups:
            act = g["facets"][g["active"]]
            if len(act): Ks = Ks + spring(g["n"], g["stick"]).assemble(FacetBasis(m, e, facets=act, intorder=2))
        u = solve(Ks, f)
        changed = 0
        for g in groups:
            fb = FacetBasis(m, e, facets=g["facets"], intorder=2)
            un = np.einsum("i,ijk->jk", g["n"], fb.interpolate(u).value).mean(axis=1)
            new = un > -1e-6            # pressing into the desk (or touching): in contact
            changed += int((new != g["active"]).sum()); g["active"] = new
        if changed == 0: break

    # stresses at the element level (P2 -> evaluate at quadrature points)
    ub = ib.interpolate(u)
    eps = sym_grad(ub)
    sig = 2 * mu * eps + lam * eye(trace(eps), 3)
    s = sig  # shape (3,3,nel,nq)
    vm = np.sqrt(0.5 * ((s[0,0]-s[1,1])**2 + (s[1,1]-s[2,2])**2 + (s[2,2]-s[0,0])**2)
                 + 3 * (s[0,1]**2 + s[1,2]**2 + s[0,2]**2))
    # principal stresses
    S = np.moveaxis(s, (0, 1), (-2, -1))
    pr = np.linalg.eigvalsh(S)
    s1 = pr[..., -1]
    xq = ib.mapping.F(ib.quadrature[0])  # (3, nel, nq) quadrature points
    def where(a):
        i = np.unravel_index(np.argmax(a), a.shape); return [round(float(xq[k][i]), 1) for k in range(3)], float(a[i])
    vm_at, vm_max = where(vm)
    s1_at, s1_max = where(s1)
    # 99th percentile (peaks at sharp corners are mesh-dependent)
    vm99 = float(np.percentile(vm, 99.9))

    # displacements: at the load and at the tip
    fbL2 = FacetBasis(m, e, facets=lf, intorder=2)
    uL = fbL2.interpolate(u).value.mean(axis=(1, 2))
    P = ib.probes(np.array(c["tip"], float)[:, None])
    utip = (P @ u).reshape(-1)
    res = dict(case=case, F_N=F, tets=int(m.t.shape[1]), dofs=int(ib.N), iterations=it + 1,
               load_area_mm2=round(float(A), 2),
               load_point_disp_mm=[round(float(x), 4) for x in uL],
               tip=c["tip"], tip_disp_mm=[round(float(x), 4) for x in utip],
               vm_max_MPa=round(vm_max, 1), vm_max_at=vm_at, vm_999pct_MPa=round(vm99, 1),
               s1_max_MPa=round(s1_max, 1), s1_max_at=s1_at,
               contact={g["name"]: f'{int(g["active"].sum())}/{len(g["facets"])} facets touching' for g in groups})
    # where do the high stresses sit? the 20 worst quadrature points, grouped
    flat = np.argsort(vm.ravel())[::-1][:400]
    pts = np.array([[xq[k].ravel()[j] for k in range(3)] for j in flat])
    res["hot_zone_bbox"] = [pts.min(0).round(1).tolist(), pts.max(0).round(1).tolist()]
    return res, m, u, ib, vm

if __name__ == "__main__":
    case = sys.argv[1]; F = float(sys.argv[2]) if len(sys.argv) > 2 else 300.0
    res, m, u, ib, vm = run(case, F)
    print(json.dumps(res, indent=1))
    np.savez(D + f"{case}-result.npz", p=m.p, t=m.t, u=u[ib.nodal_dofs].T if hasattr(ib, 'nodal_dofs') else u,
             vm=vm.mean(axis=1))
