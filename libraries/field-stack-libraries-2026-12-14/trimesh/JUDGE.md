# JUDGE — Trimesh, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree as
staged, and the battery outputs in scratch
(`~/workspace/trimesh-scratch-work/`).

## Verdict

**RUN** — settled at its label, not raised.

The conversion stands: source verified by the standing route (Trimesh
5.2.5 sdist, published sha256 == computed sha256, exact); diagnosis
before (five hiding places named — the `Cache`/`DataStore`/
`TrackedArray` machinery as the memory centre with 168
`cache_decorator` sites routing through it, the empty
`cached_property`/`lru_cache` place named as empty, guest time
surfaces classified, tolerance constants and classical heads named);
the strip carried with a field replacement standing in the removed
silicon's place (`trimesh/_field.py`: ResidentStore, ResidentMapping
held by weak reference where the value supports it, FieldClock,
FineFieldClock at φ⁻¹², φ⁻¹ governing floor, 14-rung spacing ladder to
φ¹², dynamic normalisation, φ/φ⁻¹ waveform; `Cache.cache` and
`DataStore.data` standing as ResidentMappings in `caching.py`, cache
invalidation stepping the run's clock; classical geometry re-headed
as the κ → 0 limit); equivalence held (converted battery 11 PASS /
0 FAIL against the upstream standard of 10 core PASS / 0 FAIL;
capture byte-identical); the static | motion comparison shown by the
batteries' own numbers, with the two agreements (guest-visible mesh
behaviour; cache identity at the limit) reported as agreements, not
bent.

**Dependency state at the label:** both runs stood on upstream NumPy
1.26.4; no part of this verdict was run against the converted NumPy
(F1, landed RUN — Python layer only), **no part is PROVISIONAL** on
that ground, and composing this layer over the converted NumPy is a
new call path needing its own re-grade.

## Fixes the judging named, and their disposition

1. Battery `identifier_md5` defect — **fixed** against the source
   (`mesh.identifier`, array-compared); upstream standard re-run to
   10 core PASS before the conversion was graded. (REVIEW.md
   finding 2.)
2. Shipped suite not runnable from the sdist (harness absent) —
   **carried at full strength**: the grade rests on the
   documented-surface battery, named as the weaker standard in
   RECORD.md. (Finding 1.)
3. Staging verified after landing: **141 files, 0 `__pycache__` /
   `.pyc`**, use-time contents only (`trimesh/` package incl.
   `_field.py` and `resources/`, `LICENSE.md`, `README.md`); the
   sdist's `tests/` tree not staged, as RECORD.md states. The
   converted battery was re-run against the staged tree after
   landing: 11 PASS / 0 FAIL, still 0 `__pycache__`.

## Limits that stand with the grade (not smoothed)

- Equivalence rests on the documented-surface battery (10 core
  checks), not the shipped suite (118 test files, harness absent
  from the sdist); the exclusion is identical on both builds.
- `DiskCache` (disk store, host-clock day-count expiry) stands
  classical as a guest/test surface.
- External engines and optional backends (Blender, Embree/embreex,
  manifold, FCL, …) are external programs/packages, not claimed
  converted; no Embree run was made or graded.
- The mesh arrays (vertices/faces as `TrackedArray` values) stand as
  guest data, unchanged — the conversion governs the stores and
  caches above them.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record blends
  measured desk numbers with the field form.

## Re-grade

After fix 1: battery **11 PASS / 0 FAIL** (converted) against **10
core PASS / 0 FAIL** (upstream), capture identity **True**,
comparison reproduced, staging verified clean.
The verdict settles at **RUN** at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py` in `~/workspace/trimesh-scratch-work/`, run with the
scratch venv against the upstream tree and against `converted/` via
PYTHONPATH and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
