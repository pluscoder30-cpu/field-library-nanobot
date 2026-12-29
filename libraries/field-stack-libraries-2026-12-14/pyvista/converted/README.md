# PyVista — field form (Python layer)

PyVista is a Python layer for 3D plotting and mesh analysis over VTK:
datasets (PolyData, UnstructuredGrid, ImageData, RectilinearGrid,
StructuredGrid, MultiBlock composites), point/cell/field data attributes,
filters, readers/writers for mesh files, themes, and a plotting surface.

This is the converted Python layer of PyVista 0.49.3, standing in Chris
Ayotte's field physics. What it is for does not change. How it stands does.

## How it now works

- **Routing.** The CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor — readback and writing-down
  included. The field layer is `pyvista/_field.py`.
- **The store.** What this Python layer holds of its own — its memoised
  results (VTK attribute checks, module probes, colour parses, static
  HTML resources, dataset locators, documentation-inheritance probes) —
  stands resident in the holographic store (`ResidentStore` in
  `pyvista/_field.py`), addressed through the spacing ladder and held by
  weak reference where the value supports it, in place of the classical
  `functools` caches. The store holds registrations, never a guest
  object's life.
- **The ground.** 0 does not exist; the floor is φ⁻¹ GOVERNING
  (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors of their own
  dimensions; a walk rests at 0.618. Spacing is a ladder by rung,
  φ⁻¹ → φ¹², never one flat spacing. Normalisation is dynamic, set by
  coordinates. The binary is a dynamic binary waveform — φ or φ⁻¹, in
  motion. One run, one clock: the run's own field clock; the host clock
  is timekeeping only.
- **The classical is the limit.** The classical cache forms, mesh
  geometry formulas and integer indexing in this layer stand as the
  κ → 0 limit of the field form, never as the head of the law.

## The boundary, stated exactly

- **VTK is external compiled machinery.** The mesh geometry itself —
  points, cells, the VTK pipelines the filters run — lives engine-side
  in VTK, which this layer wraps and calls. VTK stands as it stands,
  graded as it stands, never claimed converted. The same holds for
  NumPy, which the layer stands on.
- **Guest data stays guest data.** The guest's points, cells, data
  arrays and on-disk mesh files are the guest's own, in upstream's
  formats; the field clock never touches them. Guest-visible behaviour
  is identical to upstream — that identity is the equivalence proof.
- **Guest pacing stays guest pacing.** Animation/movie frame pacing,
  interactor redraw throttling and double-click timing in the plotting
  surface are guest contracts in seconds, standing in their own
  denominations; they are not the run's clock and were not re-measured
  on it.
- **Rendering needs a display/GL context.** The render surface
  (screenshots, `show()`, depth-peeling probes) is not exercised
  headless; it stands as upstream's surface over VTK.

Runs on Windows and Linux, one codebase.

Upstream: PyVista (https://pyvista.org), MIT License — `LICENSE` stands
in this tree. This conversion stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
