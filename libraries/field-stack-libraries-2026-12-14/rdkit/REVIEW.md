# REVIEW — RDKit (rdkit) (foundation slot F6)

Review of the conversion against the record, before judging.

## What was checked

- **Source route.** No sdist is published for release 2026.9.3 —
  confirmed from the PyPI JSON file list (wheels only). The wheel
  route was taken in the PyArrow/h5py form, exactly as the brief
  directed for this case: exact URL and published sha256 from the
  same metadata, computed sha256 matched exactly before any
  processing. Recorded at the head of RECORD.md.
- **Diagnosis before.** The wheel's contents were inventoried before
  any edit (294 `.py` overall, 253 / 50,451 lines excluding Contrib;
  63 extension modules). The boundary is stated exactly: molecule
  objects live engine-side in the C++ core; the graded layer is the
  Python layer.
- **Equivalence standard.** The shipped UnitTest suite is not in the
  wheel — the weaker standard (shipped doctests over a named subset
  + documented-surface battery) is named as weaker at every place
  the grade is stated, not buried. The two upstream doctest failures
  over unshipped `test_data/` are named with their cause; EmbedLib
  is carried as identical-counts rather than quietly dropped, which
  is the right call for a conversion target.
- **Five hiding places.** Each is itemised from grep evidence over
  the layer, including the two honest subtleties: the layer's only
  `lru_cache` is unreachable fallback code (named in-effect empty,
  no removal claimed), and `sping`'s PDF timestamp is guest data,
  not a run clock. Seeds are classified exactly as guest contracts
  and proven honoured (seeded coordinates identical in the capture).
- **The strip.** `_field.py` stands on the landed Rich pattern with
  the fine clock added. Registration is by weak reference, verified
  live both ways (store grows on factory creation, empties after
  the objects are dropped) — the lifecycle lesson applied, not just
  cited. EmbedLib's diagnostic accumulator is a real conversion of
  a real clock site, on the fine clock in its own dimension.
- **Limits at full strength.** The C++ core, the fmcs seconds
  timeout contract, the utility progress timings, and the `Data/`
  per-call disk reads all stand named unconverted. The fmcs call is
  correct: converting a guest's seconds contract to field steps
  would falsify the contract, and the record says so plainly
  instead of inventing a substitute.
- **Batteries.** Doctest subset identical per file (20 passed both
  builds), EmbedLib identical counts, battery 8+SKIP → 9 PASS,
  capture byte-identical including both sha256 values and the
  seeded conformer coordinates. The comparison table reports the
  core and guest-data rows as agreements.
- **Staging.** Use-time only; the `Data/Data` nesting error from
  the first copy was caught by the byte-identity verification,
  removed, and re-verified — the verification did its job and the
  record says so. 287 files, no `__pycache__`.

## Findings for the judge

1. The grade label must carry its limit in the label itself:
   **RUN — Python layer only (binding-layer label)**, with the
   weaker equivalence standard named at the grade.
2. No code fix is named. The named unconverted sites are standing
   limits, not defects, and stand as recorded.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
