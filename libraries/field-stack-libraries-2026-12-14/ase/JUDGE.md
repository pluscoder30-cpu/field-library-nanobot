# JUDGE — ASE, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree
as staged, and the battery outputs in scratch
(`~/workspace/ase-scratch-work/`).

## Verdict

**RUN — Python layer, standing on upstream NumPy/SciPy** — settled
at its label, not raised. Dependency state stated exactly: both
battery runs used upstream NumPy 2.5.5 / SciPy 1.18.1 / matplotlib
3.11.2; no graded part touches the converted-NumPy (F1) or
converted-SciPy (F2) question, and **no part of the verdict is
PROVISIONAL** on that ground (the SciPy form). Composing this layer
over the converted layers is a new call path and needs its own
re-grade.

The conversion stands: diagnosis before (ASE 3.30.0, digest-verified
sdist and wheel, wheel byte-identical to sdist across all 1,207
`.py` files; five hiding places named, the clock place named at its
exact extent); the strip carried with a field replacement standing
in every removed silicon's place (`ase/_field.py`: ResidentStore,
FieldClock, φ⁻¹ governing floor, 14-rung spacing ladder to φ¹²,
dynamic normalisation, φ/φ⁻¹ waveform; Atoms and both calculator
bases registered resident by weak reference — lifecycle verified
live, store 0 → 1 → 0; the layer's four module-level memos resident;
classical guest models and formulae re-headed as the κ → 0 limit);
equivalence held (converted suite subset 143 passed / 0 failed,
identical per file to upstream; converted battery 12 PASS / 0 FAIL
against the upstream standard of 11 PASS + field SKIP; guest-visible
capture byte-identical, trajectory sha256 identical); the
static | motion comparison shown by the batteries' own numbers,
with the three agreements (guest-visible data; guest data and
contracts; delegated machinery) reported as agreements, not bent.

## Fixes the judging named, and their disposition

1. Battery-side errors in the first battery run (VelocityVerlet
   `timestep=` signature, Lennard-Jones check distance, the
   CODATA-2014 `_e` value, the neighborlist return form) — **fixed
   in the battery**, upstream re-run to 11 PASS / 0 FAIL / 1 SKIP,
   and the fixed battery is the standard the converted build was
   held against. (REVIEW.md finding 2.)
2. `wannier.py` `_field` import missing after the decorator patch —
   **fixed** before any run; converted build imports clean.
   (Finding 3.)
3. Brief-vs-source discrepancy on a compiled helper surface —
   **named at the head of RECORD.md**; no binding-layer label
   applies, and none was taken. (Finding 1.)

## Limits that stand with the grade (not smoothed)

- The equivalence standard is a named 12-file subset (143 tests) of
  a 575-file shipped suite; much of the full suite drives external
  programs not present on this desk. The subset is named in
  RECORD.md, per file, with counts.
- The grade stands on upstream NumPy/SciPy/matplotlib. ASE's
  delegated arithmetic and the external calculator programs its
  interfaces drive stand as upstream machinery, not converted.
- Trajectory and database on-disk formats stand as upstream built
  them — guest formats, not re-formed; no resident claim is made
  for their contents.
- Host-clock residues (precon/oldqn/dimer/wannier timing printouts,
  loggingcalc's guest walltime list, io file-header timestamps,
  external-wait polling sleeps) stand unconverted, named in
  RECORD.md hiding place 3.
- Per-instance `cached_property` memos stand as guest-object state,
  not claimed converted.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record
  blends measured desk numbers with the field form.

## Re-grade

After fixes 1–2: suite subset **143 passed / 0 failed, identical
per file**, battery **12 PASS / 0 FAIL**, capture identity
**True**, comparison reproduced, staging verified clean — **569
files** in `converted/` (527 `.py` incl. `_field.py`, 38 package
data files, `LICENSE`, `COPYING`, `COPYING.LESSER`, `README.md`),
**0 `__pycache__`**, staged package byte-identical to the
battery-tested build tree, and the staged tree itself imported
standalone and exercised (Atoms registration live) as the final
check. The verdict settles at **RUN** at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py`, `run_subset.sh` in `~/workspace/ase-scratch-work/`,
run with the scratch venvs against the verified upstream wheel and
against the converted layer overlaid on it, proxy env stripped,
`PYTHONDONTWRITEBYTECODE=1`, and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
