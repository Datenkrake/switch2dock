// Grip texture on the dock's desk-contact faces, with CNC Kitchen's BumpMesh core
// (AGPL-3.0, via kolengri/bumpmesh-mcp's Node adapter of it).
//
// usage: BUMPMESH=/path/to/bumpmesh-mcp node texture.mjs in.stl out.stl texture.png \
//          [tile_mm=3] [amplitude_mm=0.4] [faces=JSON]
// in.stl must be in model coordinates (Z up, the desk top at z = 0).
// faces: the planes to texture, [{nz: -1|1, z, ymin, ymax}]; every other face stays smooth.
import { pathToFileURL } from 'node:url';
import { writeFileSync } from 'node:fs';
import sharp from 'sharp';

const root = process.env.BUMPMESH;
if (!root) throw new Error('set BUMPMESH to the bumpmesh-mcp folder');
const imp = (p) => import(pathToFileURL(`${root}/${p}`).href);
const { loadModel, boundsOf, inspectGeometry } = await imp('dist/geometry.js');
const { runExportPipeline } = await imp('vendor/stlTexturizer/exportPipeline.js');
const { exportSTL } = await imp('vendor/stlTexturizer/nodeExporter.js');
const { BufferGeometry, Float32BufferAttribute } = await imp('node_modules/three/build/three.module.js');

const [inPath, outPath, texPath, tileArg, ampArg, facesArg] = process.argv.slice(2);
const tile = Number(tileArg ?? 3), amp = Number(ampArg ?? 0.4);
// Default: the underside of the tray and ear on the desk top (z = 0, facing down),
// and the jaw's top under the desk (z = -(t_desk + jaw_clr) = -29.25, facing up).
const faces = facesArg ? JSON.parse(facesArg) : [
  { nz: -1, z: 0, ymin: 0, ymax: 30 },
  { nz: 1, z: -29.25, ymin: 0, ymax: 30 },
];

const geometry = await loadModel(inPath);
const pos = geometry.getAttribute('position'), nrm = geometry.getAttribute('normal');
const weights = new Float32Array(pos.count).fill(1);   // 1 = kept smooth
let picked = 0;
for (let i = 0; i < pos.count; i += 3) {
  const z = (pos.getZ(i) + pos.getZ(i + 1) + pos.getZ(i + 2)) / 3;
  const y = (pos.getY(i) + pos.getY(i + 1) + pos.getY(i + 2)) / 3;
  const nz = nrm.getZ(i);
  if (faces.some((f) => Math.abs(nz - f.nz) < 1e-3 && Math.abs(z - f.z) < 1e-3 && y >= f.ymin && y <= f.ymax)) {
    weights.fill(0, i, i + 3); picked++;
  }
}

const { data, info } = await sharp(texPath).toColourspace('srgb').removeAlpha().ensureAlpha().raw().toBuffer({ resolveWithObject: true });
const px = new Uint8ClampedArray(data);
for (let i = 0; i < px.length; i += 4) { const g = Math.round(0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2]); px[i] = px[i + 1] = px[i + 2] = g; }

const settings = {
  mappingMode: 0 /* planar XY: both faces are horizontal in the model */, scaleU: tile, scaleV: tile,
  amplitude: amp, offsetU: 0, offsetV: 0, rotation: 45,
  refineLength: Number(process.env.REFINE ?? 0.15), maxTriangles: 400000, bottomAngleLimit: 0, topAngleLimit: 0,
  symmetricDisplacement: true /* mean surface stays where it was: the jaw gap keeps its size */,
  boundaryFalloff: 0.5, boundaryFalloffCurve: 'linear', mappingBlend: 1, seamBandWidth: 0.5,
  blendNormalSmoothing: 0, capAngle: 20, noDownwardZ: false, smoothBottom: false,
  harvestFlatFaces: false, harvestTol: 0.005, snapSeamlessWrap: true,
  cylinderCenterX: null, cylinderCenterY: null, cylinderRadius: null,
  regularizeEnabled: false, regularizeSecondPassMul: 1.1, preserveUntextured: true,
};
const result = await runExportPipeline({
  positions: Float32Array.from(pos.array), faceWeights: weights,
  imageData: { data: px, width: info.width, height: info.height }, imgWidth: info.width, imgHeight: info.height,
  bounds: boundsOf(geometry), settings, regularizeOpts: {}, mode: 'export',
});
const out = new BufferGeometry().setAttribute('position', new Float32BufferAttribute(result.positions, 3));
out.computeVertexNormals();
const bytes = exportSTL(out);
writeFileSync(outPath, Buffer.from(bytes.buffer ?? bytes));
console.log(JSON.stringify({ picked_triangles: picked, before: inspectGeometry(geometry), after: inspectGeometry(out), tile, amp }, null, 1));
