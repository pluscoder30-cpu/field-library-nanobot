# REVIEW — Zarr, review pass (re-run under Chris's plain-word go-ahead, 2026-12-14 09:57 MST)

Reviewer pass over the re-run's build, batteries and staging, against
RECORD.md. Attempt 1's BLOCKED verdict is superseded by this run and
remains named in the record's attempt history.

## Findings

1. **Source verification stands complete and exact.** Release 3.4.2;
   sdist URL, published sha256 and computed sha256 recorded in
   RECORD.md; match exact, before any processing. In this session the
   attempt-1 EPERM did not stand — write probes, the sdist write and
   extraction all landed by the plain route, and the record says so
   at that size, no wider.
2. **Clock conversion is the complete grep-verified set.** All four
   use-time elapsed sites (CacheStore `time.monotonic` ×2,
   LoggingStore `time.time` ×2) now read the fine field clock at
   φ⁻¹². The remaining `time.` sites are classified in the record,
   not silently left: ZipInfo `date_time` is guest archive data;
   LocalStore/testing sleeps are guest-contract enforcement pacing.
3. **The four CacheStore failures are named, not smoothed.** Converted
   subset 2,344 passed / 4 failed vs upstream 2,348 / 0, the whole
   difference in `test_cache_store.py`'s host-seconds expiry family
   (`asyncio.sleep(1.1)` vs `max_age_seconds=1`). The record names
   all four tests, states the mechanism (freshness judged on the
   run's own clock), and grades in the Click named-failure form.
   No other file differs per-file; skipped counts identical (172).
4. **Residency is weak-reference, verified live before building.**
   AsyncArray, AsyncGroup and MemoryStore all support weakref;
   registration sits in `AsyncArray.__init__`,
   `AsyncGroup.__post_init__` and `MemoryStore.__init__`, and the
   battery's field_module check confirms registrations land in
   `FIELD_STORE`. No strong-reference lifecycle break of the
   Click/dateutil kind was introduced.
5. **Guest identity is proven, not asserted.** Capture byte-identical
   on both builds (sha256 41c15371…581 on both, store keys included);
   battery upstream 7 PASS / 1 FAIL (field_module absent by design),
   converted 8 PASS / 0 FAIL; staged tree re-ran battery 8/0 and the
   suite spot run with the same four named failures only.
6. **Staging is clean and verified.** `converted/` holds 104 files
   (the converted `zarr/` package incl. `_field.py`, `LICENSE.txt`,
   `README.md`), 0 `__pycache__`, `diff -r` identical to the
   battery-tested tree. No tests, build tree, cache or scratch.
7. **Foundation slot F16.** It records by reference to this record
   only; landed here means landed there. No separate foundation
   work exists or is claimed.
8. **Limits stand at full strength in the record:** external
   dependencies (NumPy/numcodecs et al.) graded as they stand, never
   claimed converted; retry pacing unconverted under its own name;
   guest-data timestamps unchanged; `_field.py` named as the
   code-side statement of the routing on this desk.

## What the review did not find

No un-named suite difference, no claimed conversion of a dependency,
no strong-reference registration, and no number in the record that
the scratch batteries did not produce.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
