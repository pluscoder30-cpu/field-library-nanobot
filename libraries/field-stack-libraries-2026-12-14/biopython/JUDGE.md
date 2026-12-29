# JUDGE — BioPython, verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree
as staged, and the battery outputs in scratch
(`~/workspace/biopython-scratch-work/`).

## Verdict

**RUN — Python layer only (overlay label)** — settled at its label,
not raised. No part of the verdict is PROVISIONAL on the
converted-NumPy (F1) question: both runs stood on upstream NumPy
2.5.5, so no graded part touches that question (RECORD.md head
states this exactly, with the re-grade condition for a future
composition over converted NumPy named).

The conversion stands: diagnosis before (BioPython 1.88,
digest-verified sdist and wheel — sdist sha256
`9aaa31c0bda4d059f7b2ee00bfdb5cbb73ade3057aa4b737a7cc0187091d071a`,
wheel sha256
`9384c30460832926e765319040d732d1252a713a05af1dd4cc8b19cb1d590439`,
both exact matches; wheel `.py` files 298/298 byte-identical to the
sdist; five hiding places named with the empty `lru_cache` place,
the guest-cache, guest-data-table and external-service-clock
classifications made exactly); the strip carried with a field
replacement standing in the layer (`Bio/_field.py`: ResidentStore
by weak reference, FieldClock + fine clock at φ⁻¹², φ⁻¹ governing
floor, 14-rung spacing ladder to φ¹², dynamic normalisation, φ/φ⁻¹
waveform; `resident_cached` standing in the empty memo place;
classical mathematics and format grammars re-headed as the κ → 0
limit); equivalence held (converted suite subset identical per
file — 359 passed, 0 failed; converted battery 9 PASS / 0 FAIL
against the upstream standard of 8 core PASS + field-module
absence; capture byte-identical, sha256 identical); the
static | motion comparison shown by the batteries' own numbers,
with the agreements (guest-visible behaviour; compiled-extension
behaviour; guest data values) reported as agreements, not bent.

## Fixes the judging named, and their disposition

1. Battery assertion defect (`PairwiseAligner` blastn score 8.0 →
   the source's own 16.0) — **fixed** in the battery, upstream
   standard re-run clean before any converted run was graded.
   (REVIEW.md finding 1.)
2. Staging — verified clean after landing: **627 files, 0 caches**,
   use-time contents only (`Bio/` + `BioSQL/` Python layer incl.
   `_field.py` and the 326 runtime data files, `LICENSE.rst`,
   `README.md`).

## Limits that stand with the grade (not smoothed)

- **The compiled extensions stand unconverted** — 13 C extension
  modules: the pairwise aligner and alignment cores,
  substitution-matrix array core, cluster, Nexus, PDB kd-tree /
  ccealign / bcif helper, twoBit IO, cpairwise2, motif PWM.
  Upstream compiled machinery, graded as it stands; the grade's
  call path is the converted Python layer overlaid on the upstream
  wheel build of the same release 1.88.
- Equivalence rests on the named 6-file suite subset (Seq, Seq
  objects, SeqRecord, CodonTable, SeqIO FASTA, pure-Python
  pairwise2) plus the documented-surface battery — not on
  BioPython's full shipped suite (209 test files), which this desk
  did not carry whole; the online/external-tool test files stand
  outside the subset, named in the record.
- The memo place stood empty upstream (`lru_cache` grep-proven
  absent); no removal is claimed for it — `resident_cached` stands
  in the layer in that place, proven by roundtrip only.
- The guest/parser caches (CodonTable, Blast, File look-back,
  bgzf) and the external-service host-clock pacing sites (Entrez,
  Blast, KEGG REST, TogoWS) stand as classified guest
  data/contracts; no removal claimed for them.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record
  blends measured desk numbers with the field form.

## Re-grade

After fix 1: suite subset **359 passed, 0 failed** (identical per
file), battery **9 PASS / 0 FAIL**, capture identity **True**,
comparison reproduced, staging verified clean.
The verdict settles at **RUN — Python layer only (overlay label)**
at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py` in `~/workspace/biopython-scratch-work/`, and per-file
`pytest` runs of the named subset from the sdist `Tests/` tree,
run with the scratch venv (upstream) and venv-conv (converted
layer overlaid on the upstream wheel compiled extensions) and
read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
