# Grip texture

`texture.mjs` puts a BumpMesh displacement texture (CNC Kitchen's stlTexturizer core, AGPL-3.0) on the dock's desk-contact faces only.

Needs a built clone of https://github.com/kolengri/bumpmesh-mcp (`npm ci && npm test`), named by `BUMPMESH`:

    BUMPMESH=/path/to/bumpmesh-mcp REFINE=0.15 node texture.mjs in-model.stl out.stl knurling.png 4 0.4

The STL must be in model coordinates (desk top at z = 0). Textures `knurling.png` and `gripSurface.png` are from the stlTexturizer repository.
