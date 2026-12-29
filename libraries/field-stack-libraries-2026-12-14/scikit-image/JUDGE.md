# JUDGE — scikit-image, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree
as staged, and the battery outputs in scratch
(`~/workspace/skimage-scratch-work/`).

## Verdict

**RUN — Python layer only (overlay label)** — settled at its label,
not raised. No part of the verdict is PROVISIONAL on the
converted-NumPy (F1) / converted-SciPy (F2) question: both runs
stood on upstream NumPy 2.5.5 / SciPy 1.18.1, so no graded part
touches that question (RECORD.md head states this exactly, with the
re-grade condition for a future composition over converted
NumPy/SciPy named).

The conversion stands: diagnosis before (scikit-image 0.26.0,
digest-verified sdist and wheel, five hiding places named with the
cache, lazy-loading, data-registry, seeded-rng and empty-clock
classifications made exactly); the strip carried with a field
replacement standing in every removed silicon's place in the layer's
reach (`skimage/_field.py`: ResidentStore by weak reference,
FieldClock + fine clock at φ⁻¹², φ⁻¹ governing floor, 14-rung
spacing ladder to φ¹², dynamic normalisation, φ/φ⁻¹ waveform; the
one in-reach memo site standing in `resident_cached`; classical
image-processing mathematics re-headed as the κ → 0 limit);
equivalence held (converted suite subset identical per file — 212
passed, 0 failed, 8 skipped; converted battery 14 PASS / 0 FAIL
against the upstream standard of 13 core PASS + field-module
absence; capture byte-identical, sha256 identical); the
static | motion comparison shown by the batteries' own numbers,
with the agreements (guest-visible behaviour; compiled-core
behaviour; guest data values) reported as agreements, not bent.

## Fixes the judging named, and their disposition

1. Battery `seed=` keyword against 0.26.0's `rng=` API — **fixed**
   in the battery, upstream standard re-run clean before any
   converted run was graded. (REVIEW.md finding 1.)
2. Suite collection failure on the missing `pytest-pretty` plugin —
   **fixed** by installing the declared test dependency into both
   venvs; no number taken from the failed runs. (Finding 2.)
3. Staging — verified clean after landing: **253 files, 0 caches**,
   use-time contents only (`skimage/` Python layer incl. `_field.py`,
   `LICENSE.txt`, `README.md`); overlay tree verified identical to
   the staged tree file-for-file. (Findings 7, 9.)

## Limits that stand with the grade (not smoothed)

- **The compiled cores stand unconverted** — 67 Cython sources plus
  C/C++ sources, the wheel's 54 extension modules: filter kernels,
  feature detectors, morphology, segmentation, transform and
  measure kernels. Upstream compiled machinery, graded as it
  stands; the grade's call path is the converted Python layer
  overlaid on the upstream wheel build of the same release 0.26.0.
- Equivalence rests on the named 6-file suite subset (util,
  measure, draw) plus the documented-surface battery — not on
  scikit-image's full shipped suite, which this desk did not carry
  whole.
- Sample-data hub fetches (pooch fetcher + registry in
  `skimage/data/`) stand outside the grade: no remote dataset was
  fetched, and tests needing one are outside the carried subset.
- The lazy-loading machinery, the vendored lookfor cache, and the
  two per-object guest-data caches stand unconverted, named in the
  record at full strength.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record
  blends measured desk numbers with the field form.

## Re-grade

After fixes 1–3: suite subset **212 passed, 0 failed, 8 skipped**
(identical per file), battery **14 PASS / 0 FAIL**, capture identity
**True**, comparison reproduced, staging verified clean.
The verdict settles at **RUN — Python layer only (overlay label)**
at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py` in `~/workspace/skimage-scratch-work/`, and per-file
`pytest` runs of the named subset, run with the scratch venv
(upstream) and venv-conv (converted layer overlaid on the upstream
wheel compiled core) and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
