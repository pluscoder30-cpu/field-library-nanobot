# REVIEW — Trimesh, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **The shipped suite cannot be the standard — sdist harness absent.**
   106 of the 118 shipped test files import `tests/generic.py`; the
   digest-verified sdist contains no `tests/generic.py`, no
   `tests/conftest.py` and no `models/` corpus (pyproject's lint table
   names `tests/{generic,conftest}.py`, confirming both exist outside
   the sdist). No test file was run on either build. Disposition: the
   equivalence standard stands as the documented-surface battery,
   named in RECORD.md as the weaker standard at full strength; the
   exclusion is identical for upstream and converted, so the
   comparison standard is unaffected, but the grade rests on the
   battery, not the suite.
2. **Battery identifier check corrected against the source (twice).**
   The first battery draft used `mesh.identifier_md5`, which does not
   exist in 5.2.5 (`AttributeError` on the upstream build — the
   battery's own bug, not a library difference); the landed form uses
   `mesh.identifier`, compared with `np.array_equal` (it is an array,
   not a scalar). After the fix the upstream standard stands at 10
   core PASS / 0 FAIL and the check passes identically on the
   converted build.
3. **Weak-reference holding for cached values.** The standing lesson
   (Click/dateutil/NetworkX line) is that resident-held cached objects
   are held BY WEAK REFERENCE. `ResidentMapping` therefore puts only a
   `weakref.ref` into its ResidentStore where the value supports one,
   and an address entry where it does not — numpy arrays, Trimesh's
   most common cached values, do not support weak references, so they
   stand by address entry, exactly the NetworkX fallback form. The
   guest-visible value itself lives in the mapping exactly where the
   classical dict held it. Verified by the battery's
   cached-property-identity and Cache-verify checks and by the
   identical capture (including the box's full cache-key set).
4. **Single-point conversion verified by grep.** Every cached property
   in the package routes through `caching.Cache` / `cache_decorator`
   (168 `cache_decorator` uses; `Cache` instantiated in `base.py`,
   `path/path.py`, `points.py`, `scene/`, `visual/`, `voxel/`, `ray/`).
   Converting `Cache.cache` and `DataStore.data` in `caching.py`
   therefore reaches all of them with no call-site change; grep over
   the converted tree confirms no remaining `self.cache = {}` /
   `self.data = {}` in `caching.py` and no `functools.cached_property`
   / `lru_cache` anywhere in the package on either build (the empty
   hiding place is named in RECORD.md, not claimed as a removal).
   Direct `.cache` dict access in `path.py` (`copied._cache.cache =
   cache`, `.cache.update(...)`) and `scene.py` was checked: a plain
   dict assigned over the attribute by upstream's own copy logic reads
   identically under the converted class, and the scene battery check
   passes on it.
5. **Circular-import check.** `trimesh/_field.py` imports only stdlib
   (`functools`, `math`, `weakref`, `typing`). `caching.py` imports it
   at module level; `constants.py`/`util.py` do not import `caching`,
   so no cycle arises. Full import, battery import order and the
   capture exercised without import errors on Python 3.12.3.
6. **Guest time surfaces classified, not converted.** `util.now`
   (`time.time`) feeds only `constants.log_time` (a debug-log elapsed
   seconds diagnostic); `DiskCache`'s expiry is a guest contract in
   days. Both stand unchanged and are named in RECORD.md at full
   strength; neither was re-measured on the field clock (the RDKit
   form). No other `time` import stands in the package core.
7. **Interface intact.** No public name removed or re-signed:
   `Cache`, `DataStore`, `TrackedArray`, `cache_decorator`,
   `hash_fast` and the `.cache` / `.data` attributes keep their names,
   types (dict readings) and semantics; `tol` constants unchanged.
   Battery core counts identical on both builds (10 PASS).

## What the review did not find

After the fixes: no plain-dict cache store left standing in the
converted `caching.py`; no flat-spacing or fixed-normalisation claim
left standing as a head in the rewritten README; no build tree, cache
or scratch inside `converted/` (verified at judging: see JUDGE.md).

Named and carried, not "not found": `DiskCache`, the external
engines/backends, the mesh arrays as guest data, and the unrun shipped
suite stand as RECORD.md states them.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
