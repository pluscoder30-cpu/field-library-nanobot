# REVIEW — Open3D, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery expectation corrected against the source, not assumed
   (diagnosis-stage catch).** The first battery run failed
   `registration_icp` on the upstream build: the ICP transformation
   maps source onto target, so the recovered x-translation is
   **+0.05**, not −0.05 (fitness 1.0, RMSE ~5e-16, read off the
   upstream build directly). The assertion was corrected from the
   upstream build's own output before any converted run — the
   upstream standard is 10 core PASS, and no converted number was
   ever compared against an assumed one.
2. **The wheel carries no shipped suite (review of the standard).**
   The 0.20.0 release publishes wheels only — no sdist, and no test
   tree inside the wheel (548 entries inventoried). Equivalence
   therefore rests on the documented-surface battery plus
   capture identity, named in RECORD.md as the weaker standard, not
   smoothed. The battery covers both converted sites directly
   (`lru_cache`, `ml3d_cache`) as well as the headless geometry
   surface.
3. **The classical memoisation place is empty upstream — verified,
   not assumed.** Grep over all 341 Python modules of the verified
   wheel for `functools.cache` / `lru_cache` / `cached_property`
   returns nothing. The record names the empty place and carries the
   conversion at the two cache sites that actually stand in the
   layer (the TensorBoard `LRUCache`, the ML disk-streamed `Cache`)
   instead of claiming a removal that does not exist.
4. **Resident-store namespace collision caught in review.** The
   first build addressed every `LRUCache` instance's entries under
   one store namespace, where upstream each instance holds its own
   dict — two live caches could have read each other's entries.
   Fixed before the battery ran: each instance addresses its own
   namespace (`tb_geometry_cache_<id>`), and the battery's
   eviction/hits/misses sequence passes against it.
5. **Weak-reference holding verified live, not assumed.** The
   `field_module` battery check stores a weakref-able object in
   `FIELD_STORE`, deletes it, and asserts the store did not keep it
   alive; the compare run shows the store's registrations stepping
   with real calls (length 0 → 3 across three LRU puts).
   Non-weakref-able values (NumPy arrays from the ML cache) fall to
   address entries by design — the NetworkX form — and the battery's
   `ml3d_cache` check exercises that path, including
   mutation-isolation of a returned value on both builds.
6. **Desk import blocker named, not worked around in the layer.**
   The compiled core links `libEGL.so.1` at import time; the desk
   lacked it. `libegl1` was installed from the desk's apt sources
   and the import stood — an environment fact recorded in
   RECORD.md. No rendering was run and no display was established;
   the render surface remains a named standing limit. The wheel's
   own Python dependencies for the graded surface were installed
   into the scratch venvs only.
7. **Interface intact.** No public name removed or re-signed:
   `LRUCache` keeps `get/put/clear/hits/misses/max_items/__str__`
   with identical observable behaviour; `Cache.__call__` keeps its
   signature, its `.npy` write, and its `cached_ids` bookkeeping;
   capture byte-identical. Grep over the converted tree confirms no
   classical cache form remains at either converted site, and the
   `_field.py` docstring is the only place the classical names
   appear as text.
8. **Guest pacing classified, not converted.** The host-clock sites
   were read in place before classification: ML visualizer
   animation timing, TensorBoard summary flush timing, and the
   examples' benchmark/progress timing. All are guest contracts in
   seconds on guest/example surfaces; per the RDKit form they stand
   in their own denominations, named in RECORD.md — none is
   presented as the run's clock, none was re-measured on the field
   clock.

## What the review did not find

No remaining classical cache at either converted site; no build
tree, cache or scratch inside `converted/` (verified: 527 files,
0 `__pycache__` / `.pyc`); no guest-visible deviation in the battery
or the capture; no number in the record taken from a failed or
assumed run.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
