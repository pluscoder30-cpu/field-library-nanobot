# REVIEW — Hypothesis, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Brief-vs-source discrepancies, named, source wins.** The brief
   expected a pure-Python library and named attrs/exceptiongroup among
   the dependencies. The digest-verified source says otherwise on
   both: release 6.173.3 carries the Rust extension
   `hypothesis._native` (platform wheels, maturin build), and its one
   declared core dependency is `sortedcontainers>=2.1.0,<3.0.0`.
   Both are named at the head of RECORD.md; the conversion took the
   overlay form (SciPy precedent) on that ground, and no overlay wheel
   would have been needed only in the pure-Python case that does not
   stand.
2. **Battery defect, caught by the battery itself.** The first battery
   and capture runs failed `strategies_core` / the capture on both
   builds (`SearchStrategy.example()` takes no settings argument in
   this release). The battery was corrected to the source's own API
   (examples collected through `@given` under `@settings`) and the
   upstream standard re-run clean: 10 core PASS, field-module FAIL by
   design. The failure was in the battery, not in the library.
3. **Cache-site scope, checked by grep over the whole source.** The
   diagnosis grep covered every use-time `.py` module: 51 functools
   memo / cached_property sites in 18 files. The 20 plain
   function-level sites in the core layer were converted to
   `resident_cached` (verified by grep over `converted/`: no
   converted site still stands on its `lru_cache`/`cache` decorator;
   the `from functools import lru_cache` import lines remain in those
   files, unused — no functional site rides on them). The remaining
   sites stand classified, not silently skipped: the ~25 `@cacheable`
   strategy sites route through the library's own thread-local
   `LRUReusedCache` (RECORD.md hiding place 1(c)), the 7
   `cached_property` sites are per-instance (1(d)), and the extras'
   8 sites stand on uninstalled external packages (1(e)).
4. **Cache contract held, proven not asserted.** `resident_cached`
   carries a real `cache_clear` (entries removed, statistics reset)
   and `cache_info` (hits/misses/maxsize/currsize); the battery's
   `converted_cache_sites` check exercises five converted functions
   (TLD table, sampler table, p_continue, seeded state, identifier
   characters) through hit/clear cycles on both builds — PASS on both
   (upstream through `lru_cache`'s own contract, converted through the
   resident form).
5. **Deadline classified exactly, not re-measured.** The deadline is
   a guest's milliseconds/timedelta contract (default 200 ms); the
   battery proves the contract standing on both builds (a 0.2 s sleep
   under a 50 ms deadline raises `DeadlineExceeded` on each). The
   remaining host-clock sites are guest diagnostics/reporting
   (RECORD.md hiding place 3(b)). When in doubt the brief said
   classify and leave standing — that is what stands.
6. **Example database classified exactly.** It is guest-visible
   κ → 0 on-disk persistence of guest examples under `.hypothesis/`;
   no part of it is a residency candidate, because its contract is
   cross-process inspectable persistence. Roundtrip battery PASS on
   both builds; no `.hypothesis` directory rides in `converted/`
   (verified: 0 found).
7. **Randomness held as guest contract.** `@seed(1234)` draws
   identical across repeated runs and the derandomized capture draws
   byte-identical across builds — proven, not re-headed.
8. **Weak-reference lifecycle honoured.** The strategy registry
   `_all_strategies` already holds by `WeakValueDictionary` upstream;
   the field layer's `register_resident` likewise holds by weak
   reference, and no guest object is held resident by the conversion.
9. **Overlay integrity checked file-for-file.** Every converted `.py`
   in the overlay venv was compared (`diff -r`, `_native*` and caches
   excluded) against the staged `converted/` tree: no differences.
   The staged tree and the graded tree are the same tree.
10. **Desk failure form stood only in ownership form.** A `cp -a`
    venv copy reported `Cannot change ownership … Operation not
    permitted` notices; the converted venv was created fresh instead.
    Contents wrote normally throughout. Scratch, venvs and TMPDIR
    stood in `~/workspace/hypothesis-scratch-work/`; disk checked
    first (`/var/tmp` 97% full, `/tmp` a 512 MB tmpfs). Proxy env was
    stripped for test runs and kept for the PyPI fetches, which fail
    without it on this desk — named in RECORD.md.
11. **Staging verification.** `converted/` verified after landing:
    153 files, 0 `__pycache__`, 0 `.pyc`, 0 `.hypothesis` — all runs
    were made with `python -B` / `PYTHONDONTWRITEBYTECODE=1`. The
    staged set is the sdist's use-time set (133 `.py` incl. `_field.py`
    and the 3 top-level modules, `py.typed`, the runtime data files),
    `LICENSE.txt`, `README.md`; the Rust sources, the compiled
    extension and any tests are not staged (the extension is upstream
    machinery supplied by the wheel, named in the record).

## What the review did not find

After the fixes: no converted memo site still standing on
`functools.lru_cache` / `functools.cache`; no guest contract
(deadline, seeded draw, database content, cache contract) replaced by
a field value; no flat-spacing or fixed-normalisation claim left
standing as a head in the rewritten documents; no build tree, cache,
scratch or `.hypothesis` residue inside `converted/`.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
