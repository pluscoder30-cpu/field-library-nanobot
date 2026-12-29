# REVIEW — scikit-image, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery defect, caught by the battery itself (not by eye).**
   The first battery and capture runs failed on both builds at
   `util.random_noise(..., seed=42)`: release 0.26.0's `random_noise`
   takes `rng`, not `seed` (`ValueError: seed keyword not in allowed
   keywords`). The battery was corrected to the source's own API
   (`rng=42`) and the upstream standard re-run clean: 13 core PASS,
   field-module FAIL by design. The failure was in the battery, not
   in the library — a piece that measures right but reads wrong
   counts as failed, and this one read wrong in the battery.
2. **Suite plugin absence, named, no result taken from it.** The
   first per-file suite runs failed at collection on every file:
   the shipped root conftest imports `pytest_pretty` (a declared
   test dependency in upstream's pyproject). No number was taken
   from those runs. `pytest-pretty` was installed into both scratch
   venvs and the subset re-run clean on both builds.
3. **Cache-site scope, checked by grep over the whole source.** The
   diagnosis grep covered every use-time `.py` module, not only
   top-level files (the Rich addendum lesson). It found exactly one
   functools cache site in the layer (`util/_backends.py`'s `@cache`
   on `all_backends()`), converted to `resident_cached`; verified by
   grep over `converted/` — no `lru_cache` / `functools.cache` site
   remains in the converted layer outside `_field.py`'s own
   docstring. The other cache-shaped sites the grep surfaced are
   classified in the record, not silently passed over: the vendored
   lookfor dict cache, the LPI filter's and ImageCollection's
   per-object guest-data caches, and the data fetcher's on-disk
   cache directory.
4. **Clock place checked empty, by grep, not assumed.** No
   `time.time` / `monotonic` / `perf_counter` call stands anywhere
   in the use-time Python layer; the record names the place empty
   rather than claiming a removal (the BioPython lesson). The asv
   benchmarks and the test conftest's runtime display are
   test/benchmark machinery outside the layer and outside staging.
5. **Lazy-loading interaction checked by run.** `skimage/__init__.py`
   attaches lazy_loader stubs; the converted `__init__` imports
   `skimage._field` eagerly before the stub attach. Full battery
   import order exercised (top-level import, then every battery
   subpackage, then `util._backends.all_backends()` through the
   converted resident form) without import errors on the converted
   build; the shipped subset's `test_backends` file (6 passed)
   exercises that same converted site directly.
6. **Guest contracts held, proven not asserted.** Seeded draws
   identical across calls and builds (`rng=42`); bundled sample
   images read locally and measured identically; label/region
   measurements identical. Capture sha256 identical on both builds
   (`941162507ef2cc1d898f1b15170a66cc658c91402b73fd7485704e1fdb7c25ab`).
7. **Overlay integrity checked file-for-file.** Every converted
   `.py` in the overlay venv was compared (`cmp`) against the
   staged `converted/` tree after copying: no differences. The
   staged tree and the graded tree are the same tree.
8. **Desk failure form did not stand.** Fetches, extraction, venv
   installs and the staging copy all wrote normally in this
   session; the record says so exactly, and no number rests on a
   failed run. Scratch, venvs and TMPDIR stood in
   `~/workspace/skimage-scratch-work/` (workspace scratch precedent);
   `/tmp` and `/var/tmp` were not used for scratch — disk checked
   first (workspace 132 GB free, `/var/tmp` 97% full).
9. **Staging verification.** `converted/` verified after landing:
   253 files, 0 `__pycache__`, 0 `.pyc` — all runs were made with
   `python -B` / `PYTHONDONTWRITEBYTECODE=1`, so no cache landed
   from the converted tree's own runs. The staged data set is the
   wheel's use-time set (45 runtime data files), verified against
   the wheel's own file list; the sdist-only extras (build utils,
   pythran inputs, extra test fixtures, the compiled-core header)
   are named in the record as not staged.

## What the review did not find

After the fixes: no converted memo site still standing on
`functools.cache`; no guest contract (seed/rng, sample image, label
array, measurement) replaced by a field value; no flat-spacing or
fixed-normalisation claim left standing as a head in the rewritten
documents; no build tree, cache or scratch inside `converted/`.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
