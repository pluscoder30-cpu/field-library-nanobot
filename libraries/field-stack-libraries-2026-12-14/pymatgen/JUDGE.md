# JUDGE — pymatgen (pymatgen-core), verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, and the campaign
home as staged (`~/workspace/opencode-field/field-stack-libraries-2026-12-14/pymatgen/`).

## Verdict

**RUN — Python layer only (binding-layer label), settled at its
label, not raised and not softened.** This re-run, carried under
Chris Ayotte's plain-word go-ahead of 2026-12-14 09:57 MST (the
attempt-1 notice's own unblocking condition), supersedes attempt
1's BLOCKED verdict, which remains named in the record's attempt
history. The converted Python layer runs in the field form —
Structure/Lattice/Composition resident by weak reference, eleven
named module-level memos resident, field clocks and ground in
`pymatgen/_field.py` — and passes the documented-surface battery
fully with a byte-identical capture. The three Cython extension
modules and all delegated machinery stand as upstream machinery,
graded as they stand, never claimed converted.

## What the record establishes

- Source verified by the verified route in this session: sdist
  and cp312 wheel re-fetched by their exact URLs; computed sha256
  matched PyPI's published digests exactly (sdist
  `0b037bd868c1b24b27cecf4a7ff63aafb23cd6679f2f634c56d579f862795d71`,
  wheel
  `975b752c1039e5743468afb6536498db6afe374a2d425d82e96db53a61fc8fe1`)
  before any processing; wheel↔sdist cross-check 204 `.py` files
  byte-identical, 0 differing.
- Distribution identity (from attempt 1's PyPI metadata reads,
  carried at their label): the library is `pymatgen-core`
  2026.12.3; `pymatgen` 2026.10.24 is a thin distribution requiring
  `pymatgen-core>=2026.9.23`.
- Dependency state settled exactly: both graded runs stood on
  upstream NumPy 2.5.5 / SciPy 1.18.1 and upstream wheels of the
  other declared dependencies (monty, spglib, orjson and family);
  no graded part touches the converted-NumPy (F1), converted-SciPy
  (F2) or converted-ASE (F5) question, and no converted orjson
  exists to touch — **no part of the verdict is PROVISIONAL**.
  Composing over any converted dependency layer is a new call path
  needing its own re-grade, named in the record.

## Battery numbers

- Equivalence standard, named at its size: neither the sdist nor
  the wheel ships a test suite (member scan: no test files), so
  the standard is a documented-surface battery (Rich form).
- Upstream: **9 PASS / 0 FAIL / 1 SKIP** (field_module absent by
  design).
- Converted: **10 PASS / 0 FAIL / 0 SKIP**; staged-tree re-run
  (staged layer overlaid on the wheel build): **10 PASS**.
- Capture: byte-identical on both builds, including CIF sha256
  `4517b011538bb35dbd65617700cfb133eb296b1215af87d7cb3f7d423d8e8c82`
  and MSONable JSON sha256
  `63cee20f716e4476676418e1d8b9d21bbb938862694bf93a8a02f34d292d774d`,
  and identical again on the staged tree.

## Staging check

Campaign home holds RECORD.md, REVIEW.md, JUDGE.md and
`converted/` with 292 files (205 `.py` incl. `_field.py`, 85
package data files, LICENSE, README.md), 0 `__pycache__`,
diff-verified identical to the battery-tested build tree for every
staged file (excluding the wheel-supplied `.so` files, which are
upstream machinery and are not staged). Use-time only.

Driver and call path for this grade: documented-surface battery +
capture-identity check + static|motion comparison,
`~/workspace/pymatgen-scratch2/battery.py`, `capture.py`,
`compare.py`, run against the upstream wheel build (venv-up) and
against the converted Python layer overlaid on the upstream wheel
build (venv-conv), and re-run against the staged tree (venv-staged)
— run and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
