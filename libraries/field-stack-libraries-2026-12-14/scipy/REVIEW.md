# REVIEW — SciPy, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery defects, caught by the battery itself (not by eye).**
   The first battery run stood at 7 PASS / 3 FAIL upstream: two were
   battery bugs — `next_fast_len(100)` is 100, not 108 (100 is already
   a fast length), and `solve_ivp`'s default `rtol=1e-3` does not
   support a 1e-6 assertion at `t=1` (measured 0.36809007… against
   `exp(-1)` 0.36787944…). Both assertions were corrected to the
   source's own values and the upstream standard re-run clean:
   9 core PASS, field-module FAIL by design. The third failure was
   the expected upstream absence of `_field`. A piece that measures
   right but reads wrong counts as failed — these read wrong in the
   battery, not in the library.
2. **Wheel filename on install.** The verified wheel, fetched under a
   short scratch name, was rejected by pip as "not a valid wheel
   filename"; no result was taken from that failed install. Renamed
   to its exact published filename, installed clean, SciPy 1.18.1 /
   NumPy 2.5.5 confirmed. The digest had already matched before any
   of this (RECORD.md head).
3. **Cache-site scope, checked by grep over the whole source.** The
   diagnosis grep covered every use-time `.py` module, not only
   top-level files (the Rich addendum lesson). It found exactly the
   seven converted sites plus the two named unconverted ones
   (`integrate/_quad_vec.py` guest-function cache — a guest contract;
   `special/_precompute/*` — build-time). No further `lru_cache` site
   stands in the converted layer: verified by grep over `converted/`
   — the only remaining `lru_cache` tokens are the unconverted
   `_quad_vec` site, the `_field.py` docstring, and upstream imports
   left in place where a converted decorator replaced the use.
4. **Circular-import check.** `scipy/_field.py` imports only
   `functools`, `math`, `typing`, `weakref`. The converted modules
   import it as `scipy._field`; `scipy/__init__.py` imports it before
   `PytestTester`. Full battery import order exercised (top-level
   import, then every battery subpackage) without import errors on
   the converted build; the shipped subset's fft file
   (`test_helper`, 31 passed) exercises the converted
   `next_fast_len` / `prev_fast_len` resident form directly.
5. **Guest contracts held, proven not asserted.** Seeded draws
   bit-identical across calls and builds; sparse arrays read back
   exactly; `solve_ivp` evaluated at the guest's `t`. Capture sha256
   identical on both builds
   (`f1377f07961eef21c46b71140238bc506d19eab987f46579770f0023289b645a`).
6. **Clock classification re-checked.** Grep confirms no
   `monotonic` / `perf_counter` elapsed enforcement in the use-time
   layer; the only `time.time()` sites are the two classified guest
   diagnostic/contract sites in `optimize` and test/build-side
   machinery outside staging. No removal was claimed for an empty or
   guest-owned place.
7. **Desk failure form did not stand.** Fetches, extraction, venv
   installs and the staging copy all wrote normally in this session;
   the record says so exactly, and no number rests on a failed run.
   `/tmp` was not used for scratch (512 MB tmpfs); all scratch,
   venvs and `TMPDIR` stood in `/var/tmp`.
8. **Staging verification.** `converted/` verified after landing:
   558 files, 0 `__pycache__`, 0 `.pyc` — all runs were made with
   `python -B` / `PYTHONDONTWRITEBYTECODE=1`, so no cache landed from
   the converted tree's own runs. (The scratch venv-conv carries its
   own caches from the wheel install; it is scratch, not staging.)

## What the review did not find

After the fixes: no converted memo site still standing on
`functools.lru_cache`; no guest contract (seed, sparse array,
integrator `t`) replaced by a field value; no flat-spacing or
fixed-normalisation claim left standing as a head in the rewritten
documents; no build tree, cache or scratch inside `converted/`.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
