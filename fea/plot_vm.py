"""Render the von Mises stress (per tet) on the surface of the parts, for the docs."""
import numpy as np, matplotlib, sys
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D = "/home/seba/kDrive/Krake/switch-dock/designs/fea/"
def surf(case):
    d = np.load(D + f"{case}-result.npz"); p, t, vm = d["p"], d["t"], d["vm"]
    f = np.vstack([t[[0,1,2]].T, t[[0,1,3]].T, t[[0,2,3]].T, t[[1,2,3]].T])
    owner = np.tile(np.arange(t.shape[1]), 4)
    key = np.sort(f, axis=1); _, idx, cnt = np.unique(key, axis=0, return_index=True, return_counts=True)
    b = idx[cnt == 1]
    return p.T[f[b]], vm[owner[b]]
fig = plt.figure(figsize=(11, 6), dpi=120)
cmap = plt.get_cmap("turbo"); vmax = float(sys.argv[1]) if len(sys.argv) > 1 else 25
views = [(20, -130, "from the desk side"), (20, -50, "from behind")]
for i, (el, az, lab) in enumerate(views):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    for case in ["v7top", "v7jaw"]:
        tri, v = surf(case)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=cmap(np.clip(v / vmax, 0, 1)), edgecolors="none"))
    ax.set_xlim(-12, 12); ax.set_ylim(-22, 22); ax.set_zlim(-40, 18); ax.set_box_aspect((24, 44, 58))
    ax.view_init(el, az); ax.set_axis_off(); ax.set_title(lab, fontsize=10)
sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, vmax))
fig.colorbar(sm, ax=fig.axes, shrink=0.6, label="von Mises stress, MPa (300 N screw force)")
fig.suptitle("v7 under 300 N clamp force: where the plastic works", fontsize=11)
plt.savefig("/home/seba/kDrive/Krake/switch-dock/images/fea-v7-stress.png", facecolor="white")
