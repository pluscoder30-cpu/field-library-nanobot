# REVIEW — pytest, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Field-head defect in `_pytest/__init__.py`, caught by the first
   converted battery run (all 8 checks SyntaxError).** The first
   converted form prepended the field docstring and the `_field`
   import ahead of the file's original `from __future__ import
   annotations`, leaving a future import after a regular import —
   a SyntaxError at import. Fixed: the docstring stands first, the
   future import second, the `_field` import after it, then the
   upstream body unchanged. Re-run: converted battery 8 PASS,
   suite subset identical per file. A piece that reads right but
   does not run counts as failed — this one did not run until the
   head stood in legal order.
2. **Battery defects, caught by the battery itself (three).** (a)
   The first battery's `location_property` check imported
   `_pytest._field` directly — by design absent upstream; the check
   was rewritten to exercise whichever descriptor class the build
   under grade actually carries in `Item.__dict__["location"]`
   (upstream `functools.cached_property`, converted
   `resident_cached_property`), proving the same compute-once,
   instance-dict contract on both. (b) `NodeId.from_string` does
   not exist in this release — the source's API is `NodeId.parse`;
   battery and capture corrected to the source (source wins).
   (c) The descriptor instance is not callable; the check now
   constructs `type(descr)(func)`. After fixes: upstream battery
   7 core PASS + field-module FAIL by design; converted 8 PASS.
3. **Capture duration text, classified not smoothed.** The first
   captures differed only in the mini guest run's summary duration
   text ("2 passed in 0.01s" upstream vs "in 0.02s" converted) —
   the guest-diagnostic host-clock surface (RECORD.md hiding place
   3(a)), which varies between any two runs. The capture now
   compares the guest-visible result counts; the final captures
   are byte-identical, sha256
   `019ce2097c4fbb4dae4bef712804f21727658cdbf8e1ab1a7e499070735268ca`
   on both builds, and the duration text's classification is named
   in the record at full strength.
4. **Cache-site scope, checked by grep over the whole source.** The
   diagnosis grep covered every use-time `.py` module. It found
   exactly five `lru_cache` sites and one `cached_property` site
   in the layer, all converted; verified by grep over the
   converted tree — no `lru_cache` / `functools.cache` /
   `cached_property` site remains outside `_field.py` itself, the
   `doctest.py` guest-object `isinstance` check (a guest contract:
   a guest's own `cached_property` must still be recognised), and
   a comment in `mark/__init__.py`. No shipped test in the subset
   exercises a `cache_clear`/`cache_info` contract on the
   converted functions, but the battery exercises both directly
   and the contract stands for real in `resident_cached` (the
   Xarray lesson, applied before it could bite).
5. **Clock places checked, classified exactly, not assumed.** Every
   host-clock read in the layer stands in `_pytest/timing.py` and
   its consumers (durations, junitxml, terminal, pytester,
   subtests) or in `stepwise.py`'s cache timestamps — all
   guest-facing diagnostics/data, none a run clock, none silently
   replaced; a guest's seconds surface is not re-measured on the
   field clock (RDKit fmcs lesson), and the fine field clock at
   φ⁻¹² stands in its own dimension for guest-contract elapsed
   (ZeroMQ lesson). The pacing place (`time.sleep` in use-time
   code) is empty, grep-proven — `MockTiming.sleep` is the shipped
   suite's test double, a guest/test contract. `MockTiming` itself
   patches `_pytest.timing`'s `time`/`perf_counter`/`sleep` names;
   because the timing centre was not re-routed, that contract
   stands exactly as the suite expects it.
6. **Weak-reference lifecycle honoured.** `Item.location`'s
   resident form registers the instance by weak reference and
   stores the value in the instance's own dict — the store never
   holds a guest item's life. Fixture/session registries and the
   pytester `WeakKeyDictionary` were not re-routed; no guest
   test/fixture object is held resident by the conversion.
7. **Guest contracts held, proven not asserted.** Captured output
   and terminal widths identical (`wc`/`wcs` in the capture);
   `.pytest_cache` lastfailed/nodeids/stepwise behaviour identical
   (shipped `test_cacheprovider` 68 + `test_stepwise` 18, both
   builds); nodeids, warning-filter parses and assertion
   expressions identical in the capture, byte for byte.
8. **Runner form verified.** Both suite runs were driven by the
   one scratch-venv upstream pytest 9.2.0
   (`venv-runner/bin/python -B -m pytest`), differing only in
   `PYTHONPATH` (the tree under grade); the battery's
   field-module check proves the converted run actually imported
   the converted tree (FAIL upstream by design, PASS converted),
   so the identical counts are counts of two different trees, not
   the same tree twice.
9. **Desk failure form stood only in ownership form.** `tar`
   extraction reported `Cannot change ownership … Operation not
   permitted` notices; extraction was completed through Python
   `tarfile` (data filter), contents wrote normally, and no number
   rests on a failed run. Scratch, venv and TMPDIR stood in
   `~/workspace/pytest-scratch-work/`; disk checked first
   (`/var/tmp` 97% full, `/tmp` a 512 MB tmpfs).
10. **Staging verification.** `converted/` verified after landing:
    87 files, 0 `__pycache__`, 0 `.pyc` — all runs were made with
    `python -B` / `PYTHONDONTWRITEBYTECODE=1`. The staged set is
    the wheel's use-time set (83 `.py` incl. `_field.py`, 2
    `py.typed`), `LICENSE`, `README.md`; tests are not staged
    (they ride the sdist in scratch for the batteries, they are
    not use-time contents of the converted layer). The staged
    tree was compared file-for-file (`diff -r`) against the
    graded `conv-src` tree: no differences.

## What the review did not find

After the fixes: no converted memo site still standing on
`functools.lru_cache` / `functools.cached_property`; no guest
contract (duration surface, cache file, cache timestamp, captured
output, cache contract) replaced by a field value; no
flat-spacing or fixed-normalisation claim left standing as a head
in the rewritten documents; no build tree, cache or scratch inside
`converted/`.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
