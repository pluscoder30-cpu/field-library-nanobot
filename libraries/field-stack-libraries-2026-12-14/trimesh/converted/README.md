# Trimesh — field form

Import, export, process and analyse triangular meshes, standing in
Chris Ayotte's field physics.

## How it works now

- **Routing:** the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor — readback and writing-down
  included. The field layer is `trimesh/_field.py`.
- **Store:** what Trimesh caches stands resident in the holographic
  store. The per-object caches in `trimesh/caching.py` — the `Cache`
  behind every `@cache_decorator` mesh property (area, volume, normals,
  edges, bounds, mass properties and the rest, across `Trimesh`,
  `Path`, `Scene`, point clouds, voxel and colour objects) and the
  `DataStore` holdings of tracked vertex/face arrays — hold their
  entries in a `ResidentMapping`: a dict whose entries also stand in a
  `ResidentStore`, addressed through the spacing ladder, held by weak
  reference where the value supports it. Cache invalidation (the
  data-hash `verify()` clearing the store) steps the run's own clock.
- **Clock:** one run, one clock — `FieldClock` in `_field.py`, starting
  at the governing floor φ⁻¹ and advancing by φ⁻² per step, never zero,
  never the host clock. A fine clock at φ⁻¹² stands in its own dimension
  for fine guest measurements.
- **Ground:** 0 does not exist; the floor is φ⁻¹ GOVERNING
  (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors of their
  own dimensions; a walk rests at 0.618; spacing is a 14-rung ladder
  φ⁻¹ → φ¹²; normalisation is dynamic, set by coordinates in
  [φ⁻¹, φ]; the binary is a dynamic binary waveform, states φ or φ⁻¹,
  in motion.
- **κ → 0 limits:** guest-visible mesh geometry — vertex/face values,
  areas, volumes, normals, the tolerance constants in
  `trimesh/constants.py` (`tol.zero` and family, the guest's own
  floating-point comparison tolerances), integer indexing and the
  classical geometry arithmetic — stands as the κ → 0 limit of the
  field form: the values guests and the battery read, beneath which
  the floor, ladder and dynamic normalisation govern.
- **Guest data stays guest data:** vertices, faces, transforms, seeded
  sampling and the on-disk mesh formats (STL, PLY, OBJ, glTF and the
  rest) are the guest's, unchanged in form. External engines reached
  through `trimesh/interfaces/` and the ray backends (Blender, Embree
  and friends) are external programs, not part of this library, and are
  not claimed converted. `DiskCache` (the test-corpus disk cache) and
  the `log_time` debug-timing decorator stand as guest diagnostics,
  named in the campaign record, not as the run's clock.

Runs on Windows and Linux, one codebase.

Upstream: Trimesh by Michael Dawson-Haggerty and contributors, MIT
License (`LICENSE.md` stands in this tree). This conversion stands
under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
