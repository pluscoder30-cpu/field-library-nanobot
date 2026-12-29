# Xarray — field form (Python layer)

Xarray is a library for labelled multi-dimensional arrays in Python:
Dataset, DataArray and Variable objects with named dimensions,
coordinates and indexes, built on NumPy and pandas.

This is the converted Python layer of Xarray 2026.12.0, standing in
Chris Ayotte's field physics:

- What the Python layer holds stands resident in the holographic store
  (`xarray/_field.py`, `ResidentStore`), addressed through the
  holographic address spacing — a spacing ladder by rung, φ⁻¹ → φ¹² —
  not load-and-freed per call from value-domain caches on the CPU side.
  The layer's six memo sites (backend plugin registry, chunk-manager
  registry, module-availability check, HTML static files, package
  distributions report, chunk-break helper) stand in `resident_cached`
  in place of `functools.lru_cache` / `functools.cache`, with the
  cache contract (`cache_clear`, `cache_info`) held.
- The run's clock is the field clock (`FieldClock`): it starts at the
  governing floor φ⁻¹, advances by φ⁻² per step, never zero, never the
  host clock. A fine clock at φ⁻¹², its own dimension, stands for
  guest-contract elapsed measurement.
- The ground: 0 does not exist; the floor is φ⁻¹ GOVERNING (Chris's
  ruling, 2026-12-14), φ⁻² and φ⁻¹² standing as floors of their own
  dimensions; a walk rests at 0.618; the binary is a dynamic binary
  waveform, states φ or φ⁻¹, in motion; normalisation is dynamic, set
  by coordinates. Classical labelled-array mathematics stands as the
  κ → 0 limit of the field form, never as the head of the law.
- Guest data stays guest data: Dataset/DataArray/Variable values,
  indexes and coordinate state, and datetime / cftime values — guest
  timestamps are guest data, distinct from the run's clock, and are
  never replaced by field-clock values. A guest's seconds-denominated
  contract is not re-measured on the field clock.
- Routing: the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor, readback included. One run,
  one clock. Whatever is built runs on both Windows and Linux, one
  codebase.

**Limits, stated where the record states them:** Xarray in this
release is pure Python (wheel `py3-none-any`); there is no compiled
core in the library itself. Its backends — netCDF4, h5netcdf, the
scipy backend, zarr, pydap and the backend file-manager's own
`LRUCache` over open backend files — are external machinery, graded as
they stand, never claimed converted. NumPy (F1) and pandas stand as
upstream dependencies for this grade (pandas is not on this board);
see RECORD.md for the exact dependency state.

Upstream: Xarray, https://xarray.dev — Apache-2.0; the upstream
LICENSE stands in this tree. This work stands under Chris's Dual
License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
