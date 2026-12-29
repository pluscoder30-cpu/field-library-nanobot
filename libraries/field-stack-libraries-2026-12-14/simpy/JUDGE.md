# JUDGE — SimPy, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree
as staged, and the battery outputs in scratch
(`~/workspace/simpy-scratch-work/`).

## Verdict

**RUN** — settled at its label, not raised.

The conversion stands: diagnosis before (SimPy 4.1.2, digest-verified
sdist, five hiding places named — including the empty cache place,
the guest-visible event heap and resource stores classified as guest
data, and the clock model classified site by site: guest-modelled
time, the realtime guest wall-clock contract, seeded randomness as a
guest contract); the strip carried with a field replacement standing
in every removed silicon's place (`simpy/_field.py`: ResidentStore
with weak registration, FieldClock, FineFieldClock at φ⁻¹² standing
ready in its own dimension, φ⁻¹ governing floor, 14-rung spacing
ladder to φ¹², dynamic normalisation, φ/φ⁻¹ waveform,
`resident_cached` with its contract held for real; environments and
resources registered in the store by weak reference; the classical
event-stepping form re-headed as the κ → 0 limit description);
equivalence held (shipped suite 141 passed / 0 failed / 10
deselected on both builds, identical per file; converted battery
8 PASS / 0 FAIL against the upstream standard of 7 core PASS + field
FAIL by design; capture sha256 identical); the static | motion
comparison shown by the batteries' own numbers, with the agreements
(guest-modelled time, the realtime contract, guest-visible
behaviour, seeded randomness) reported as agreements, not bent.

## Fixes the judging named, and their disposition

1. Four battery defects (wrong `peek()` expectation, a nonexistent
   `ConditionValue.ok`, a hand-computed seeded expectation, a
   store-size assertion sensitive to other checks' references) —
   **fixed in the battery**; every one failed identically on the
   upstream build, proving the library was not their source.
   Re-ran: suite identical per file, battery 8/8 converted, capture
   identical. (Named in REVIEW.md finding 2.)

## Limits that stand with the grade (not smoothed)

- `simpy/rt.py` stands unconverted and byte-identical: the realtime
  environment's `factor` is a guest's seconds-denominated wall-clock
  synchronisation contract, and re-measuring it on the field clock
  would falsify it. Named at full strength in RECORD.md.
- No guest-visible time value changed — deliberately: SimPy carries
  no guest-contract elapsed surface of its own (no Gymnasium `"t"`
  analogue), so the conversion's clock work is the classification
  itself plus the run's own field clock standing in the layer.
- The 10 benchmark-marked tests stand deselected on both builds
  (pytest-benchmark absent; the sdist's own pytest configuration
  deselects them too). Equivalence rests on the remaining 141
  shipped tests plus the battery — the full shipped suite minus
  that named mark, a stronger standard than a subset.
- test_rt's wall-clock-duration assertions are load-sensitive by
  design (one failure on the first upstream pass under load, 9/9 on
  re-run and in both recorded full passes) — recorded, not smoothed.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record
  blends measured desk numbers with the field form.

## Re-grade

After the battery fixes: shipped suite **141 passed, 0 failed,
10 deselected**, identical per file on both builds; battery
**8 PASS / 0 FAIL** converted; capture **sha256 identical** to
upstream; comparison reproduced; staging verified clean: **15
files, 0 `__pycache__` / `.pyc`**, use-time contents only (the
`simpy/` package incl. `_field.py` and `py.typed`, `LICENSE.rst`,
`README.md`).
The verdict settles at **RUN** at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py` in `~/workspace/simpy-scratch-work/`, and per-file
`pytest` runs of the shipped suite, all driven by the one
scratch-venv upstream pytest 9.2.0 (`venv-runner/bin/python -B -m
pytest`, proxy env stripped, `PYTHONDONTWRITEBYTECODE=1`,
`PYTHONPATH` set to the tree under test) against the upstream build
and against `converted/`, and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
