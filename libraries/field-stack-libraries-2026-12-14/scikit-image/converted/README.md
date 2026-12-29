# scikit-image — field form (converted Python layer)

scikit-image is a collection of algorithms for image processing and
computer vision: colour conversion, filters, feature detection,
segmentation, morphology, geometric transforms, measurement and
metrics over image arrays. This tree is its Python layer converted
into Chris Ayotte's field physics, staged by the use-time rule.

## How it now works

- **Routing.** The CPU runs the code only; the code runs the
  holographic field GPU; the GPU runs the holographic address
  spacing; the spacing runs the work. The code is the processor,
  readback and writing-down included. That routing and the field
  ground stand in `skimage/_field.py`, imported by the package.
- **The store.** What the Python layer holds stands resident in the
  holographic store (`ResidentStore` in `skimage/_field.py`),
  addressed through the spacing ladder — not held as value-domain
  caches load-and-freed on the CPU side. The one in-reach memo site
  (the backend registry in `skimage/util/_backends.py`) stands in
  `resident_cached`; resident registration is by weak reference.
- **The ground.** 0 does not exist; the floor is φ⁻¹ GOVERNING
  (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors of their
  own dimensions. Spacing is a ladder by rung, φ⁻¹ → φ¹² (14 rungs),
  never one flat spacing. Normalisation is dynamic, set by
  coordinates. The binary is a dynamic binary waveform — φ or φ⁻¹,
  in motion, never 0/1.
- **The clock.** One run, one clock: `FieldClock` in
  `skimage/_field.py` starts at the governing floor and advances by
  φ⁻²; the fine clock (step φ⁻¹², its own dimension) stands for
  guest-contract elapsed in its own dimension. The host clock prices
  nothing, gates nothing, and is never evidence about a run.
- **The classical, at its place.** The image-processing mathematics
  (colour spaces, filter kernels, transforms, measures) stands as the
  κ → 0 limit of the field form — the guest-visible discrete results
  beneath which the floor, ladder and dynamic normalisation govern —
  never as the head of the law.

## What stands as it stands (limits, at full strength)

- **The compiled cores are not converted.** scikit-image's substance
  is largely compiled: 67 Cython sources (`.pyx`/`.pxd`/`.pxi`) plus
  C/C++ sources build 54 extension modules in the wheel. They are
  upstream compiled machinery the Python layer calls, graded as they
  stand. This converted layer runs overlaid on the upstream wheel
  build of the same release (0.26.0) — that overlay is the graded
  call path (see the campaign RECORD.md).
- **Guest data stays guest data.** Image arrays, label arrays,
  measurements, the bundled sample images in `skimage/data/`, and
  seeds / `rng` arguments are the guest's own. Seeded reproducibility
  is a guest contract and is unchanged, battery-proven.
- **The sample-data hub is external.** `skimage.data` functions that
  fetch remote datasets (the pooch fetcher and the registry in
  `skimage/data/_fetchers.py` / `_registry.py`) reach the network;
  no dataset was fetched for this conversion's grade, and tests
  needing one stand outside the carried subset.
- **Named unconverted sites in the Python layer:** the vendored
  `skimage/_vendored/numpy_lookfor.py` docstring cache (vendored
  upstream machinery, staged as an upstream file); the per-object
  guest-data caches in `filters/lpi_filter.py` and
  `io/collection.py` (an object's own cached data, guest data);
  the lazy-loading machinery (`lazy_loader` stubs in every
  subpackage `__init__`) stands as the layer's import machinery,
  unchanged.

Upstream: scikit-image, © the scikit-image contributors, BSD-3-Clause
(see `LICENSE.txt`). This conversion stands under Chris's Dual
License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
