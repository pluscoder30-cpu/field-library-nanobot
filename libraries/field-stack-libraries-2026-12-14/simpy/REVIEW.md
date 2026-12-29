# REVIEW — SimPy, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **The clock classification was settled from the source before any
   strip (diagnosis finding, not a build defect).** Three kinds of
   time stand in this library and they are not interchangeable:
   `Environment.now` and every scheduled-event time are the guest's
   own modelled time (guest data — arithmetic and ordering proven
   identical, no value re-headed); `rt.py`'s `monotonic`/`sleep`
   pacing is a guest's seconds-denominated wall-clock contract
   (byte-identical, unconverted, per the RDKit fmcs lesson); seeded
   randomness is a guest contract that lives in the guest's own
   model code (the library carries no RNG). Any conversion that had
   moved `now` onto a field clock would have falsified every guest
   value in the library — the suite's 141 tests are, in large part,
   assertions on exactly those values.
2. **Battery defects were the battery's, on both builds equally
   (fixed in the battery, not the library).** The first battery pass
   failed four checks identically on upstream and converted builds:
   a wrong `peek()` expectation (a fresh process's first event sits
   at the current modelled time, not at its timeout's time), a
   `ConditionValue.ok` attribute that does not exist in SimPy 4
   (`bool(...)` is the form), a hand-computed seeded expectation
   that did not match the actual seeded sequence (the actual
   sequence, [8, 10, 11, 13, 23], is identical on both builds), and
   a store-size assertion in the field check that counted other
   checks' still-referenced environments (replaced with the exact
   per-key weak-registration check). After the fixes: upstream
   7 core PASS + field FAIL by design; converted 8 PASS / 0 FAIL.
3. **Weak registration holds the lifecycle line.** Environments and
   resources are registered by weak reference with a removal
   callback (Click/dateutil/h5py lesson): the battery's field check
   proves the `("env", id)` registration is present while the
   environment lives and gone after it is dropped and collected.
   The store never owns a guest object's life; the guest-visible
   heap, queues and `Store.items` were left exactly as guests read
   them.
4. **Host-clock residue, honestly scoped.** Grep over the converted
   tree confirms the only `monotonic`/`sleep` site is `rt.py`,
   byte-identical to upstream and named in RECORD.md as the standing
   limit. No host-clock read stands in `core.py`, `events.py` or the
   resources package on either build — the base library never had
   one; its clock model is the guest-modelled time at finding 1.
5. **Cache place empty, named empty.** Grep over the whole package:
   no `lru_cache`, `functools.cache` or `cached_property` site
   exists upstream. `resident_cached` stands in `_field.py` in the
   landed pattern with `cache_clear`/`cache_info` held for real
   (battery-proven), and no removal is claimed for the empty place.
6. **Changed-file surface verified.** `diff -rq` against the
   verified upstream tree: exactly four differences — `_field.py`
   added; `__init__.py`, `core.py`, `resources/base.py` edited.
   `rt.py` and `events.py` cmp-verified byte-identical. No other
   module was touched.
7. **test_rt sensitivity named, not smoothed.** On the first
   upstream pass one test_rt test failed under desk load; the file
   passed 9/9 on immediate re-run and in both recorded full passes
   (upstream and converted). test_rt asserts wall-clock durations —
   that is the guest contract it tests — and the sensitivity is
   recorded in RECORD.md rather than hidden.
8. **Interface intact.** No public name removed or re-signed:
   `Environment` / `RealtimeEnvironment` / events / resources keep
   their upstream signatures (suite-proven); `simpy.__version__`
   still resolves (test_version passes on both builds, via the
   runner venv's digest-verified wheel metadata). Capture
   byte-identical on both builds.

## What the review did not find

No compiled piece anywhere in the source (pure Python, `py3-none-any`
wheel); no runtime dependency to classify (pyproject declares none);
no build tree, cache or scratch inside `converted/` (verified:
15 files, 0 caches).

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
