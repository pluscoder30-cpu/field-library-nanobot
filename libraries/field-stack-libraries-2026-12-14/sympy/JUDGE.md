# JUDGE — SymPy, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree
as staged, and the battery outputs in scratch
(`/var/tmp/field-stack-scratch/sympy/`).

## Verdict

**RUN** — settled at its label, not raised.

The conversion stands: diagnosis before (SymPy 1.14.0, digest-verified
sdist, five hiding places named, the `cacheit` cache system named as
the memory-model centre, the ground types classified from
`sympy/external/gmpy.py`, the clock place classified site by site);
the zero meeting stated at full strength and proven an agreement by
the batteries (symbolic zero is guest-visible mathematics, unchanged;
the field floor governs the substrate and the field layer introduces
no numeric zero of its own); the strip carried with a field
replacement standing in every removed silicon's place
(`sympy/_field.py`: ResidentStore, ResidentMemoState, FieldClock and
fine clock, φ⁻¹ governing floor, 14-rung spacing ladder to φ¹²,
dynamic normalisation, φ/φ⁻¹ waveform; the cache centre and every
direct memo site resident in the store under their upstream names
and exact contracts; classical symbolic mathematics re-headed as the
κ → 0 limit); equivalence held for the run standard (SymPy's own
suite, five named files run per-file, identical on both builds:
350 passed, 0 failed, 1 skipped, 3 xfailed; documented-surface
battery 9 PASS / 0 FAIL converted against 8 core PASS + field FAIL
by design upstream; capture byte-identical, sha256
`35a51d0985d7460017fdc3143ab82eceeab5f853e5c25af857a80c87146c5b4d`
on both); the static | motion comparison shown by the batteries' own
numbers, with the agreements (guest-visible behaviour; symbolic
zero; the cache contract; ground-type arithmetic) reported as
agreements, not bent.

## Fixes the judging named, and their disposition

1. Cache-miss frame shape (extra Python frame broke the
   deprecation stacklevel the suite asserts) — **fixed** by the
   direct-call `ResidentMemoState` form; re-ran `test_numbers`
   identical to upstream. (REVIEW.md finding 2.)
2. PYTHONPATH suite call path importing the upstream package —
   **discarded and replaced** by in-tree test copies, run and
   removed; no number from the discarded path stands in the record.
   (REVIEW.md finding 3.)
3. Battery/capture defects (list knots; `integral` name) —
   **fixed** in the battery; re-ran 8 core / 9 converted PASS,
   capture identical. (REVIEW.md finding 4.)
4. Last grep-found memo site (`testing.runtests_pytest.sympy_dir`)
   — **converted** to `resident_cached`; re-ran battery 9 PASS.
   (REVIEW.md finding 6.)
5. Staging verification — **verified**: **836 files, 0 caches**
   (`__pycache__`/`.pyc`), use-time contents only (`sympy/` package
   incl. `_field.py` and its runtime data files, `LICENSE`,
   `README.md`); the temporarily copied test files were removed
   before this verification; all runs made with
   `PYTHONDONTWRITEBYTECODE=1`.

## Limits that stand with the grade (not smoothed)

- The equivalence standard is the named 5-file subset (350 tests),
  not SymPy's full 612-file shipped suite; the subset spans the
  cache centre, core arithmetic/numbers, the object model and
  printing, and the rest of the library is covered by the
  documented-surface battery, not by shipped-suite files.
- The ground types (python/gmpy/flint backends) and the dependency
  mpmath stand as external machinery, graded as they stand, not
  converted.
- `evalf`'s per-call `_cache` dict (a guest-scoped contract) and
  `cached_property` per-instance values stand unconverted, named at
  full strength in RECORD.md.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record blends
  measured desk numbers with the field form.

## Re-grade

After fixes 1–5: suite subset **350 passed, 0 failed, 1 skipped,
3 xfailed** (identical upstream and converted, per file), battery
**9 PASS / 0 FAIL**, capture identity **True**, comparison
reproduced, staging verified clean. The verdict settles at **RUN**
at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py` in `/var/tmp/field-stack-scratch/sympy/`, and per-file
`pytest -p no:cacheprovider` run with the scratch venv against the
upstream tree and against the converted tree (test files copied in,
run, removed), proxy env stripped, run and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
