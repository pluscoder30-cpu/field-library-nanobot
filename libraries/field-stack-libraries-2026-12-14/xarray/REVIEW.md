# REVIEW — Xarray, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Cache-contract defect, caught by the shipped suite (not by
   eye).** The first converted run of
   `xarray.tests.backends.test_plugins` failed **9 tests** (14
   passed) where upstream passed all 23: the shipped tests call
   `list_engines.cache_clear()` and read
   `list_engines.cache_info().misses / .currsize` — the guest-visible
   cache contract of the converted site. The first `resident_cached`
   form carried a no-op `cache_clear` and no `cache_info`. Fixed in
   `xarray/_field.py`: `cache_clear` actually removes the function's
   entries from `FIELD_STORE` and resets its statistics, and
   `cache_info` returns hits/misses/maxsize/currsize. Re-run:
   `test_plugins` **23 passed, 5 skipped**, identical to upstream,
   and the full subset re-run identical per file. A piece that
   measures right but reads wrong counts as failed — this one read
   wrong until the contract stood.
2. **Battery defect, caught by the battery itself.** The first
   battery run failed `rolling` on both builds
   (`KeyError: Window dimensions ('x',)` — a bare `DataArray`'s
   default dimension is `dim_0`, not `x`). The battery was corrected
   to the source's own API (`rolling(dim_0=2)`) and the upstream
   standard re-run clean: 7 core PASS, field-module FAIL by design.
   The failure was in the battery, not in the library.
3. **Cache-site scope, checked by grep over the whole source.** The
   diagnosis grep covered every use-time `.py` module. It found
   exactly six functools memo sites in the layer, all converted to
   `resident_cached`; verified by grep over `converted/` — no
   `lru_cache` / `functools.cache` site remains in the converted
   layer outside `backends/file_manager.py`'s docstring mention of
   `functools.lru_cache` and its import of Xarray's own `LRUCache`
   class (the backend file-manager cache, classified in the record,
   not a converted site) and `_field.py` itself. The
   `cached_property` place is **empty, grep-proven** — no site, no
   removal claimed (the BioPython lesson).
4. **Clock place checked, classified exactly, not assumed.** No
   `time.time` / `perf_counter` / `datetime.now` call stands
   anywhere in the use-time Python layer. The one time-adjacent
   site, `backends/common.py`'s retry `time.sleep` in milliseconds,
   is a guest-contract wait in backend machinery — not re-measured
   on the field clock (RDKit fmcs lesson), no removal claimed.
   Datetime/cftime values are guest data throughout, proven
   unchanged by `test_coding_times` (319 passed on both builds) and
   the capture.
5. **Weak-reference lifecycle honoured.** Dataset/DataArray carry
   `__weakref__` slots upstream and the locks module holds state in
   a `WeakValueDictionary`; the field layer's `register_resident`
   holds registrations by weak reference, and no guest object
   (Dataset, index, coordinate) is held resident by the conversion.
6. **Guest contracts held, proven not asserted.** Datetime guest
   values identical (`t0` in the capture, byte-identical capture
   sha256 `91a64644b28f1ea268a8878b60c1cd63ca4f60acf08dd79e148a6eecf28d4be9`
   on both builds); labelled selection, groupby and rolling results
   identical; every converted cache site exercised directly by the
   battery (`converted_cache_sites` PASS on both builds, through the
   resident form on the converted build).
7. **Overlay integrity checked file-for-file.** Every converted
   `.py` in the overlay venv was compared (`diff -r`, tests and
   caches excluded) against the staged `converted/` tree after the
   `_field.py` cache-contract fix was copied over: no differences.
   The staged tree and the graded tree are the same tree.
8. **Desk failure form stood only in ownership form.** `tar`
   extraction and the `cp -a` venv copy reported `Cannot change
   ownership … Operation not permitted` notices; contents wrote
   normally, and no number rests on a failed run. Scratch, venvs
   and TMPDIR stood in `~/workspace/xarray-scratch-work/`; disk
   checked first (`/var/tmp` 97% full, `/tmp` a 512 MB tmpfs).
9. **Staging verification.** `converted/` verified after landing:
   129 files, 0 `__pycache__`, 0 `.pyc` — all runs were made with
   `python -B` / `PYTHONDONTWRITEBYTECODE=1`. The staged set is the
   wheel's use-time set (124 `.py` incl. `_field.py`, `py.typed`,
   the 2 static runtime files), `LICENSE`, `README.md`; tests are
   not staged (they ride the wheel in scratch for the batteries,
   they are not use-time contents of the converted layer).

## What the review did not find

After the fixes: no converted memo site still standing on
`functools.lru_cache` / `functools.cache`; no guest contract
(datetime value, index, coordinate, cache contract) replaced by a
field value; no flat-spacing or fixed-normalisation claim left
standing as a head in the rewritten documents; no build tree, cache
or scratch inside `converted/`.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
