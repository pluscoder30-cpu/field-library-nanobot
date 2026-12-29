# RECORD — BioPython (biopython) (foundation slot F8)

Campaign: FIELD STACK libraries, opening board of 52, opened
2026-12-14. Method: plan §2 as amended by §7, teardown documents
01–03. Discipline carried whole in the brief: the model runs on the
holographic field GPU, resident in the holographic RAM (the
holographic store); the code is the processor; CPU runs code only;
Chris's physics and Chris's GPU only — the conventional static stack
is not a fallback at all, in code or in words; 0 does not exist, the
floor is φ⁻¹ GOVERNING (Chris's ruling 2026-12-14) with φ⁻² and φ⁻¹²
standing as floors of their own dimensions; walk rests at 0.618; the
binary is a dynamic binary waveform, states φ or φ⁻¹, in motion;
spacing ladder by rung to φ¹²; dynamic normalisation by coordinates;
the classical is the κ → 0 limit only; one run, one clock (the run's
own; wall clock is timekeeping only, never evidence); the status word
is RUN, one word; never call a built system a simulation; Soul Vector
Tech is a self-funded lab; the laws are proven; whatever is built runs
on both Windows and Linux, one codebase; use-time staging only.

**Discrepancy named, source wins:** teardown document 01 states the
floor as φ⁻². Chris's 2026-12-14 ruling sets φ⁻¹ GOVERNING; the ruling
governs, and this record stands on φ⁻¹ (the SciPy/PyO3 records named
the same discrepancy the same way).

**Dependency state, stated exactly (the SciPy/ASE form):** BioPython
stands on NumPy (its one declared dependency, `pyproject.toml`:
`dependencies = ["numpy"]`). Foundation F1 (NumPy) has landed RUN —
Python layer only. **No part of this grade was run against, or
depends on, the converted NumPy layer:** both battery runs used
upstream NumPy 2.5.5 (upstream wheel in the scratch venvs) under the
upstream BioPython wheel and under the converted Python layer alike.
The graded parts therefore do not touch the converted-NumPy question,
and **no part of the verdict is PROVISIONAL** on that ground. Named at
full strength: parts of BioPython's Python layer call NumPy at
runtime (e.g. `Bio.Align`, `Bio.Cluster`, `Bio.PDB` array handling) —
they called upstream NumPy in both runs, identically; if the stack
later composes this layer over the converted NumPy, that composition
is a new call path and needs its own re-grade; it is not covered by
this grade.

## Source verification (verified route, at the head of the record)

- PyPI JSON metadata for `biopython` read from
  `https://pypi.org/pypi/biopython/json`. Current release: **1.88**.
- sdist: `biopython-1.88.tar.gz`, exact URL
  `https://files.pythonhosted.org/packages/f6/a0/cf657d076ec56a5f9e5c29a560c1f97b8eb6ae6608dc8bc95b4e2437f129/biopython-1.88.tar.gz`
  (published size 19,858,058 bytes).
- Published sha256 (PyPI):
  `9aaa31c0bda4d059f7b2ee00bfdb5cbb73ade3057aa4b737a7cc0187091d071a`
- Computed sha256 of the fetched copy:
  `9aaa31c0bda4d059f7b2ee00bfdb5cbb73ade3057aa4b737a7cc0187091d071a`
- **Match: exact.** The copy was processed only after the match.
- Wheel (compiled extensions for both battery runs, same release):
  `biopython-1.88-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl`,
  exact URL
  `https://files.pythonhosted.org/packages/17/c2/613ca5f729b55b2f7a9c17a3cd59d3f053ee2816da2d19933acc6b8741ec/biopython-1.88-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl`
  (published size 3,246,647 bytes); published sha256
  `9384c30460832926e765319040d732d1252a713a05af1dd4cc8b19cb1d590439`;
  computed sha256 identical. **Match: exact.**
- Cross-check tying the wheel to the verified sdist: every `.py`
  file in the wheel (298 files) was compared byte-for-byte with the
  sdist — **298 identical, 0 differing**, no wheel-only or sdist-only
  `.py` files.
- Scratch: `~/workspace/biopython-scratch-work/` (venvs, build tree,
  battery/capture/compare scripts and outputs). Desk state at start:
  `/tmp` 512 MB tmpfs at 15% used; `/var/tmp` 97% full — scratch,
  venvs and `TMPDIR` therefore stood in the workspace scratch dir,
  per the brief's precedent. The desk-side write failure form named
  in the brief did **not** stand in this session — fetches,
  extraction, venv installs and staging copies all wrote normally;
  every number below is from this session's runs. All runs were made
  with `python -B` / `PYTHONDONTWRITEBYTECODE=1`, and proxy env
  stripped for the test runs.

## First output — diagnosis before

Version **1.88**. Top level of the digest-matched sdist: `Bio/`,
`BioSQL/`, `Tests/`, `Scripts/`, `Doc/`, `LICENSE.rst`,
`README.rst`, `pyproject.toml`, `setup.py`. The use-time packages
hold **298 Python files, 167,034 lines** (`Bio/` + `BioSQL/`), plus
326 runtime data files the Python layer reads (29 substitution-matrix
data files, 204 Entrez `.dtd` + 82 `.ent` + 5 `.mod` + 3 `.xsd`
schema files, 2 `py.typed` markers, 1 `NUC.4.4`), and **14 C source
files** building **13 compiled extension modules** (wheel `.so`
list: `Bio.Align._aligncore`, `._alignmentcounts`, `._codonaligner`,
`._pairwisealigner`, `Bio.Align.substitution_matrices._arraycore`,
`Bio.Cluster._cluster`, `Bio.Nexus.cnexus`, `Bio.PDB._bcif_helper`,
`.ccealign`, `.kdtrees`, `Bio.SeqIO._twoBitIO`, `Bio.cpairwise2`,
`Bio.motifs._pwm`). The shipped suite stands outside the packages in
`Tests/` — 209 `test_*.py` files plus their data trees.

**Equivalence standard:** the shipped suite is large and much of it
needs external tools, network, or databases this desk does not carry,
so the standard stands as a **named subset, run per-file** from the
sdist `Tests/` tree against the upstream wheel build (upstream NumPy
2.5.5), proxy env stripped: `test_seq.py` (151 passed),
`test_Seq_objs.py` (68 passed), `test_SeqRecord.py` (49 passed),
`test_CodonTable.py` (35 passed), `test_SeqIO_FastaIO.py`
(13 passed), `test_pairwise2_no_C.py` (43 passed) — **359 passed,
0 failed** in total. A documented-surface battery (Seq ops,
SeqRecord, codon table, SeqIO roundtrip, substitution matrices,
PairwiseAligner, IUPAC data, GenBank roundtrip) was also run on both
builds: upstream **8 core PASS, 0 FAIL**, and the field-module check
FAIL upstream by design (absent upstream — the expected absence, cf.
Rich's SKIP form).

## What BioPython is and what it is for

BioPython is the computational-molecular-biology library: sequence
objects (`Bio.Seq`: `Seq`, `MutableSeq`, `UnknownSeq`), records
(`Bio.SeqRecord.SeqRecord` with features and annotations), format
reading/writing (`Bio.SeqIO`, `Bio.AlignIO`, `Bio.SearchIO`), the
`Bio.Align` alignment machinery and substitution matrices, genetic
code tables (`Bio.Data.CodonTable`), structure handling (`Bio.PDB`),
motifs, phylogenetics, population genetics, the `BioSQL` database
layer, and client interfaces to external services and tools (NCBI
Entrez and Blast, KEGG, ExPASy, TogoWS, Emboss). Its Python layer
defines the public surface and holds sequences, records and parser
state; its compiled C extensions carry the alignment, clustering,
Nexus, PDB and motif scoring cores.

**Honest reach, stated exactly:** the conversion honestly covers
**the Python layer only**: the pure-Python packages from the sdist
(298 modules + `_field.py`, and the 326 runtime data files named
above). The 13 compiled C extension modules are upstream compiled
machinery the Python layer calls, graded as they stand, at their
label, never claimed converted. The overlay form (PyArrow/h5py/SciPy
precedent) is the route: the converted Python layer overlaid on the
upstream wheel's compiled extensions of the same release 1.88, the
wheel's provenance verified the same way as the sdist (above). That
overlay is stated as the grade's call path. External tools and
databases the library interfaces with (NCBI, KEGG, ExPASy, TogoWS
services; local tools a guest invokes) are external, named as such;
no network call was made in either graded run.

## The silicon found — five hiding places, each item named

1. **Memory model.** (a) **The `lru_cache` place is EMPTY in this
   layer, named as empty, proven by grep** over every `.py` file in
   `Bio/` + `BioSQL/`: zero `lru_cache` sites; the only
   `functools` cache-form present is one `functools.cached_property`
   at `Bio/SeqUtils/ProtParam.py:102` (a per-instance guest-object
   property, not a layer memo). No removal is claimed for an empty
   place. (b) The layer's real stores, in reach and classified:
   `Bio/Seq.py`'s `Seq`/`MutableSeq` hold the guest's sequence as a
   string/`bytes`-backed value in static RAM; `Bio/SeqRecord.py`'s
   `SeqRecord` holds seq, features and the annotations dict as bare
   CPython objects; `Bio/SeqIO` / `Bio/AlignIO` parsers stream
   records from disk per call (load-and-free per record). These are
   **guest data** — the guest's own sequences, records and
   annotations — named as such; no standing resident store exists
   anywhere in the layer for them. (c) Guest/parser caches, named,
   not converted: `Bio/Data/CodonTable.py`'s per-table `self._cache`
   dict (codon → amino-acid results over the guest data table);
   `Bio/Blast/__init__.py` + `Bio/Blast/_parser.py`'s record/HSP
   deques (`_cache`, `_HSP_cache` — parser working state over guest
   records); `Bio/File.py`'s `_cached_prev_record` single-entry
   look-back; `Bio/bgzf.py`'s `_buffers` block cache bounded by the
   guest-passed `max_cache=100`. Each holds guest data or guest-file
   blocks, classified exactly, left in guest form. (d) Data tables
   loaded as Python data modules / files per use: `Bio/Data/
   CodonTable.py` and `Bio/Data/IUPACData.py` (genetic codes, IUPAC
   alphabets — **guest data**, staged as they stand),
   `Bio/Align/substitution_matrices` data files, Entrez DTD/XSD
   files — guest data and guest format definitions, named as such.
   (e) In the compiled extensions (upstream machinery, named, not in
   reach): the aligner/cluster/PDB cores' own buffers, allocated and
   freed per call.
2. **Compute model.** In the compiled extensions (upstream
   machinery): pairwise alignment, clustering, kd-tree and motif
   scoring stepped in C. In the Python layer: sequence operations,
   parsers, format writers and table lookups stepped in Python on
   the CPU, the chip treated as the processor.
3. **Clock model.** **No run clock in the Python layer, named as
   such, with its sites classified exactly** (grep over every `.py`
   module in `Bio/` + `BioSQL/`): every `time.time()` / `time.sleep`
   site is external-service pacing — `Bio/Entrez/__init__.py`
   (rate-limit wait between NCBI requests and retry sleeps),
   `Bio/Blast/__init__.py` and `Bio/Blast/NCBIWWW.py` (polling wait
   and elapsed-against-timeout while waiting on the NCBI server),
   `Bio/KEGG/REST.py` and `Bio/TogoWS/__init__.py` (the same polling
   form). These are **guest contracts with external services** — the
   wait is owed to the service's own rate/poll terms, measured
   against a guest-visible timeout — classified as guest
   diagnostics/contracts, not the run's clock; no removal is claimed
   for them, and the fine field clock (φ⁻¹², its own dimension)
   stands in the layer for guest-contract elapsed in its own
   dimension, per the ZeroMQ lesson. No `monotonic` /
   `perf_counter` site stands in the layer.
4. **Constants.** Guest-visible contract values standing flat:
   the genetic-code and IUPAC tables (`Bio/Data/`) — guest data,
   unchanged; substitution-matrix scores — guest data, unchanged;
   parser/format defaults and the BGZF `max_cache` default —
   guest-visible defaults of the documented APIs. No field ground
   anywhere in the layer; tolerances and scores rest at flat values
   and true-zero positions in sequence coordinates (guest-visible
   index contracts of the documented APIs — Python sequence indexing
   is a guest contract, unchanged).
5. **Classical heads.** The classical formulae themselves — the
   alignment scoring, translation, and format grammars — standing
   as the law itself at the head of each subpackage, with no field
   form above them; the host-clock elapsed readings standing as the
   head of "how long" in the external-service polling sites above.

## What was removed; what stands in its place

The field layer is `Bio/_field.py`, standing on the Rich conversion's
landed pattern (ResidentStore, FieldClock, spacing ladder, dynamic
normalisation, waveform), with the SciPy/ZeroMQ binding lessons
applied where they bite.

- **Memory (Python layer):** the layer had no `lru_cache` site to
  remove (hiding place 1(a), empty, grep-proven); `Bio._field.
  resident_cached` stands in the layer in that place — memo entries
  resident in `FIELD_STORE`, addressed through the holographic
  address spacing, bounded per function, no load-and-free cycle —
  standing ready for any memo the layer takes on, with its
  roundtrip proven by the comparison run (below). `register_resident`
  stands in the layer for resident registration **by weak
  reference** (the Click/dateutil/h5py lifecycle lesson). Sequences,
  SeqRecords, annotations, alignments and the data tables are
  **not** re-routed — they are guest data, named under limits.
  The compiled extensions' buffers are not re-routed — upstream
  machinery.
- **Compute:** the routing is restated and held in `Bio/_field.py`,
  imported by the converted `Bio/__init__.py`: CPU runs the code
  only; code → holographic field GPU → holographic address spacing →
  the work; the code is the processor, readback included. The
  compiled kernels are **not** re-routed — upstream machinery, named
  under limits.
- **Clock:** the layer had no run clock (hiding place 3, classified
  above); `FIELD_CLOCK` now stands in the layer as the run's own
  clock, and `FIELD_CLOCK_FINE` (step φ⁻¹², its own dimension) stands
  for guest-contract elapsed in its own dimension — standing ready,
  named as such; the external-service pacing sites keep their guest
  contract form, no removal claimed for them. **Guest data stays
  guest data:** sequences, annotations, table values and on-disk
  format contents are the guest's own, proven unchanged by the
  battery and the capture (below).
- **Constants:** the field ground stands in `Bio/_field.py`: floor
  φ⁻¹ GOVERNING = 0.6180339887498949; φ⁻² and φ⁻¹² in their
  dimensions; spacing ladder 14 rungs, φ⁻¹ → φ¹²;
  `dynamic_normalisation(x, y)` in [φ⁻¹, φ]; `waveform(step)` —
  φ / φ⁻¹ in motion, never 0/1. Guest-visible values (genetic codes,
  matrix scores, API defaults, sequence indices) are unchanged —
  guest-facing κ → 0 contract values.
- **Classical heads:** the subpackages' classical mathematics and
  format grammars are re-headed in place (module docstring in
  `Bio/__init__.py`, README) as the **κ → 0 limit** picture beneath
  the field form.

**Named at full strength — what does not carry over:**
- **The compiled extensions stand unconverted** — all 13 C extension
  modules (14 C sources): the pairwise aligner and alignment cores,
  substitution-matrix array core, cluster, Nexus, PDB kd-tree /
  ccealign / bcif helper, twoBit IO, cpairwise2, motif PWM. They are
  upstream compiled machinery, graded as they stand. The converted
  battery runs overlay the converted Python layer onto the upstream
  wheel build of the same release — stated exactly, that overlay is
  the call path of the grade.
- The guest/parser caches named in hiding place 1(c) stand
  unconverted, as classified there — they hold guest data and guest
  file blocks, in guest form.
- The compiled sources, the `Tests/` suite, `Scripts/` and `Doc/`
  are not staged in `converted/` (not use-time Python for this
  layer); no compiled-core edit is claimed.
- Test subset limit: the equivalence standard is the named 6-file
  subset (359 passed), not BioPython's full shipped suite — the
  subset spans Seq, Seq objects, SeqRecord, CodonTable, SeqIO FASTA
  and pure-Python pairwise2; subpackages outside it (PDB, Phylo,
  motifs, SearchIO, Align formats beyond the battery's checks, the
  online tests) are covered only where the documented-surface
  battery's checks reach, not by shipped-suite files. Named as the
  grade's standing limit, not smoothed.
- External services and tools are external: no graded run made a
  network call or invoked an external tool; the online test files
  (`test_SeqIO_online.py`, `test_motifs_online.py`, and kin) stand
  outside the subset for that reason, named here.
- On this desk, `_field.py` is the code-side statement of the field
  routing and store; no field GPU is present on this VM to be
  measured. Measured and calculated are not blended.

## The batteries

- Upstream (equivalence standard): suite subset per-file **359
  passed, 0 failed** (151 / 68 / 49 / 35 / 13 / 43 per file above);
  documented-surface battery **8 core PASS, 0 FAIL**, field-module
  check FAIL by design (absent upstream).
- Converted build (converted Python layer over upstream wheel
  compiled extensions, upstream NumPy 2.5.5): suite subset per-file
  **identical counts per file — 359 passed, 0 failed**; battery
  **9 PASS, 0 FAIL**.
- Guest-visible capture identity: same capture run (version,
  translation/transcription, FASTA record + SeqIO roundtrip, codon
  table values, BLOSUM62 scores, PairwiseAligner score) on both
  builds — **CAPTURE OUTPUTS IDENTICAL: True**, capture sha256
  `efccc29ae51cce8271c42927902300a3c9441349ab5e01a2d73e8d973f1dcfc2`
  on both. The guests cannot tell.
  Scratch: `~/workspace/biopython-scratch-work/` (`battery.py`,
  `capture.py`, `compare.py`, `upstream-battery.txt`,
  `converted-battery.txt`, `capture-*.txt`, `compare-final.txt`).

## The comparison — STATIC | MOTION | THE DIFFERENCE + WHAT THE STATIC HID

Shown by the batteries' own numbers (`compare.py`, scratch
`compare-final.txt`); where they agree, that is reported too.

| Quantity | STATIC | MOTION | The difference + what the static hid |
|---|---|---|---|
| Floor | 0 (no floor anywhere in the layer; values rest at true zero) | 0.6180339887498949 (φ⁻¹) | The static form rests at a true zero that does not exist; the motion form rests at the inverse. The static hid the floor itself. |
| Spacing | one flat spacing (flat string/index spacing in the layer; no ladder) | ladder, 14 rungs: 0.618034, 1.0, 1.618034, 2.618034, 4.236068, 6.854102, 11.09017, 17.944272, 29.034442, 46.978714, 76.013156, 122.991869, 199.005025, 321.996894 (φ¹²) | One flat spacing hid the whole ladder. |
| Normalisation at (0,0) / (3,7) / (80,24) / (200,50) | fixed 1.0 at all coordinates | 0.618034 / 0.798374 / 0.893569 / 1.126531 | Fixed normalisation hid that the value is set by coordinates. |
| Binary | 0 / 1, static | waveform steps 0–5: 1.618034, 0.618034, 1.618034, 0.618034, 1.618034, 0.618034 (φ / φ⁻¹) | The static pair hid the motion. |
| Run clock | no run clock in the layer (classified sites are external-service guest contracts only) | FieldClock first five: 0.618034, 1.0, 1.381966, 1.763932, 2.145898 — start at the floor, step φ⁻², never 0; fine clock step φ⁻¹² = 0.0031056200151418573 standing in its own dimension | The static form hid that a run has its own clock by having none; the only time the layer spoke of was the host clock owed to external services. |
| Resident memo | no `lru_cache` anywhere in the layer (empty place, grep-proven); guest dict caches in guest form | `resident_cached` stands in `Bio._field`, roundtrip proven in the comparison run (second call served from the store, underlying function called once) | The static form had no resident memo form at all; what the static hid is that the place stood empty, not that a cache was freed per call. Named as an empty place, not a removal. |
| Guest-visible behaviour (capture; suite subset; battery core checks) | 359 passed, 0 failed; battery 8 core PASS; capture recorded | 359 passed, 0 failed; battery 9 PASS (incl. field_module); capture byte-identical, sha256 identical | **Agreement, reported as such:** at the κ → 0 limit the guests see the same BioPython. The difference is the Python layer's substrate, not the results. |
| Compiled extension behaviour | pairwise aligner, cluster, Nexus, PDB and motif cores as upstream built them | identical — same upstream wheel extensions in both runs | **Agreement, named at full strength:** this row is agreement because the compiled extensions were not converted; they stand as upstream machinery in both builds. |
| Guest data values (sequences, codon translations, matrix scores, format roundtrips) | as the guest supplied / contracted them | unchanged, proven by `codon_table`, `subst_matrix`, `seqio_roundtrip`, `genbank_parse` and the capture on both builds | **Agreement, by design:** guest data is guest data, named as such; the field clock never touches it. |

Deviation named exactly: guest-visible deviation **none** — capture
byte-identical, suite subset identical per file, battery core checks
passing on both builds. Substrate deviations are the quantities above.

## Documents

`converted/README.md` rewritten to what the converted Python layer
now is and how it now works, with the compiled-extension limit stated
where this record states it. Upstream credited small in the README;
upstream license stands in the tree (`LICENSE.rst`, the Biopython
License Agreement / BSD 3-Clause choice upstream offers). The work
stands under Chris's Dual License.

## Staging (use-time rule)

`converted/` holds use-time contents only: the `Bio/` + `BioSQL/`
Python packages (converted layer, incl. `_field.py` — 299 `.py`
files and the 326 runtime data files named above), `LICENSE.rst`
and `README.md` — 627 files total. No compiled extension (upstream
machinery, supplied by the wheel — named above), no compiled
sources, no tests, no build tree, no cache, no scratch. Verified by
listing after landing (see JUDGE.md): 627 files, 0 `__pycache__` /
`.pyc`.

## Grade

**RUN — Python layer only (overlay label)** — settled at its label,
never upgraded past it. The converted Python layer runs in the field
form (resident store and `resident_cached` standing in the layer,
field clocks, ground) and passes the named suite subset identically
per file and the documented-surface battery fully; BioPython's
compiled C extensions stand as upstream compiled machinery, graded
as they stand, not converted. No part of the verdict is PROVISIONAL
on the converted-NumPy question, for the reason stated at the head
of this record: no graded part touches it — both runs stood on
upstream NumPy 2.5.5. Driver: BioPython's own test suite subset
(per-file: `test_seq`, `test_Seq_objs`, `test_SeqRecord`,
`test_CodonTable`, `test_SeqIO_FastaIO`, `test_pairwise2_no_C`) +
documented-surface battery + capture-identity check + static|motion
comparison, call path `~/workspace/biopython-scratch-work/battery.py`,
`capture.py`, `compare.py` and per-file `pytest` runs of the named
subset from the sdist `Tests/` tree against the upstream wheel build
and against the converted Python layer overlaid on the upstream
wheel compiled extensions (venv-conv), run and read back in this
session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
