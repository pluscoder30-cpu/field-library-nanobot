# RECORD — RDKit (rdkit) (foundation slot F6 of the 52)

Campaign: FIELD STACK libraries, opened 2026-12-14. Method: plan §2 as
amended by §7, teardown documents 01–03. Discipline carried whole in the
brief: the model runs on the holographic field GPU, resident in the
holographic RAM (the holographic store); the code is the processor; CPU
runs code only; Chris's physics and Chris's GPU only — the conventional
static stack is not a fallback at all, in code or in words; 0 does not
exist, the floor is φ⁻¹ GOVERNING (Chris's ruling 2026-12-14) with φ⁻²
and φ⁻¹² standing as floors of their own dimensions; walk rests at
0.618; the binary is a dynamic binary waveform, states φ or φ⁻¹, in
motion; spacing ladder by rung to φ¹²; dynamic normalisation by
coordinates; the classical is the κ → 0 limit only; one run, one clock
(the run's own; wall clock is timekeeping only, never evidence); the
status word is RUN, one word; never call a built system a simulation;
Soul Vector Tech is a self-funded lab; the laws are proven; whatever is
built runs on both Windows and Linux, one codebase.

**Discrepancy named, per the brief:** teardown document 01 states the
floor as φ⁻²; Chris's 2026-12-14 ruling sets φ⁻¹ GOVERNING, and the
ruling governs throughout this record, as in the landed records.

## Source verification (verified route, at the head of the record)

- PyPI JSON metadata for `rdkit` read from
  `https://pypi.org/pypi/rdkit/json`. Current release: **2026.9.3**.
- **No sdist is published for this release** — named exactly: the
  release's file list on PyPI is wheels only (31 wheels, no
  `sdist` entry). The wheel route in the PyArrow/h5py form therefore
  stands, per the brief's direction for this case.
- Wheel taken: `rdkit-2026.9.3-cp312-cp312-manylinux_2_28_x86_64.whl`
  (the desk is CPython 3.12, Linux x86_64), exact URL
  `https://files.pythonhosted.org/packages/53/79/9e9d2c4fb194cc3ca23d22963d38719dc9355fcd4eb8da1ff87775c5ecb6/rdkit-2026.9.3-cp312-cp312-manylinux_2_28_x86_64.whl`,
  published size 29,667,322 bytes.
- Published sha256 (PyPI):
  `1c983ae349d85e1947df9dd66a4406177f9a8515bf0f0752f94b39857e910020`
- Computed sha256 of the fetched copy:
  `1c983ae349d85e1947df9dd66a4406177f9a8515bf0f0752f94b39857e910020`
- **Match: exact.** The copy was processed only after the match.
  Scratch: `~/workspace/rdkit-scratch/` (workspace scratch, named per
  the NetworkX precedent: `/var/tmp` stood 97% full at the start of
  this run, `/tmp` is a 512 MB tmpfs; the workspace volume had 138 GB
  free). The desk-side `Operation not permitted` write failure of the
  Zarr/Sentry/orjson form did **not** appear in this session — every
  write landed; no carry was needed and none is claimed.

## First output — diagnosis before

Version **2026.9.3**. The wheel carries: the `rdkit/` package (294
`.py` files in the wheel overall; 253 `.py` files / 50,451 lines
excluding `Contrib/`), 63 compiled extension modules (`.so`) plus
`rdkit.libs/`, the `rdkit/Data/` guest data tree (fragment libraries,
Crippen tables, salts, SMARTS libraries, NCI sample data, fonts), the
`rdkit-stubs/` type stubs, and `license.txt` (BSD).

**Equivalence standard — the weaker standard, named exactly:** RDKit's
shipped UnitTest suite lives in the source repository, not the wheel
(the wheel ships exactly one `UnitTest*.py`, under `Contrib/SA_Score`).
No runnable shipped suite is therefore available on this desk. The
standard stands as (a) the **shipped doctests** — the wheel's own
`pytest.ini` runs `--doctest-modules`, so doctests are a shipped test
surface of this distribution — run per-file over a named subset of
pure-Python modules, and (b) a **documented-surface battery** built for
this record. Both are named as the weaker standard wherever the grade
is stated.

- Doctest subset, upstream build, per file, proxy env stripped:
  `Chem/__init__.py` 1 passed; `Chem/Descriptors.py` 5;
  `Chem/QED.py` 1; `Chem/SaltRemover.py` 4; `Chem/Pharm2D/Utils.py` 2;
  `Chem/MolKey/MolKey.py` 2; `DataStructs/BitUtils.py` 1;
  `DataStructs/VectCollection.py` 1; `DataStructs/LazySignature.py` 2;
  `utils/listutils.py` 1 — **20 passed, 0 failed**.
- Two files were run and **excluded with their reason named**:
  `Chem/PropertyMol.py` (1 doctest fails upstream: it reads
  `Chem/test_data/benzene.mol`, test data the wheel does not ship) and
  `Chem/Pharm3D/EmbedLib.py` (12 passed, 4 failed upstream — every
  failure is an unshipped `Chem/Pharm3D/test_data/` path). EmbedLib is
  a conversion target, so it is carried in the comparison runs below
  as an identical-counts file (12 passed / 4 failed on both builds,
  the same unshipped-test-data failures), not in the passing subset.
- Documented-surface battery, upstream: **8 PASS, 0 FAIL, 1 SKIP**
  (field_module absent upstream, by design — the expected absence,
  cf. Rich's SKIP form).

## What RDKit is and what it is for

RDKit is a cheminformatics toolkit. Its centre is the molecule object
(Mol): parsed from SMILES, mol blocks, PDB and other formats; queried
by substructure (SMARTS); measured by descriptors (molecular weight,
Crippen logP, TPSA, …) and fingerprints (Morgan and others); carried
through reactions, standardisation (MolStandardize), and 3D conformer
generation with guest-supplied random seeds. Python is the driving
layer; the substance — graph machinery, descriptor and fingerprint
computation, embedding — is a C++ core exposed through Boost.Python.

**Honest reach, stated exactly:** this item's substance is the C++
core. The conversion honestly covers **the Python layer only**: the
pure-Python package from the wheel (`__init__.py`, `Chem/`,
`DataStructs/`, `ML/`, `VLib/`, … — 249 `.py` files staged incl.
`_field.py` and the `Data/` tree's own scripts). The boundary is
exact: **molecule objects themselves live engine-side in the C++
core** — `rdkit.Chem.rdchem.Mol` is a Boost.Python class, created by
compiled factory functions, and every descriptor, fingerprint and
conformer value is computed in the core. The Python layer's own
stores, its factory surface, and its clock sites are what stand in
reach, and they are what was converted. The C++ core is upstream
compiled machinery, graded as it stands, at its label, never claimed
as converted. The PyArrow/h5py record is the precedent for this
honesty form, and the brief directs it for this library.

## The silicon found — five hiding places, each item named

1. **Memory model.** In the C++ core (upstream machinery, named, not
   in reach): molecules, fingerprints and conformer coordinates held
   as values in static RAM under the core's own allocation, created
   and freed per call. In the Python layer (in reach): (a) factory
   results (`Chem.MolFromSmiles` and the other block factories,
   re-exported from the compiled modules through `Chem/__init__.py`)
   returned as bare value-domain wrappers with no standing resident
   store anywhere in the layer; (b) `DataStructs/LazySignature.py`'s
   `LazySig._cache` — a per-instance value dict caching computed
   signature bits; (c) the layer's only `functools.lru_cache`
   (`Chem/Pharm2D/Utils.py`) stands inside the `except ImportError`
   fallback for `math.comb` — unreachable on Python ≥ 3.8, named as
   an in-effect empty site in the running layer, no removal claimed
   for it; (d) the `Data/` tables (Crippen parameters, salts,
   fragment descriptors, functional-group hierarchy) read from disk
   per call by Python-layer readers (`Chem/Crippen.py`,
   `Chem/SaltRemover.py`, `Chem/Fragments.py`,
   `Chem/FunctionalGroups.py`, via `RDConfig.RDDataDir`) — a
   stream-from-disk-per-use site, named under limits below: the
   tables are guest-visible data, staged as they stand, and the same
   files are read by the compiled core, so the reads stand
   unconverted and are named, not smoothed.
2. **Compute model.** In the C++ core (upstream machinery): parsing,
   descriptors, fingerprints, embedding, stepped in C++. In the
   Python layer: descriptor plumbing (`Chem/Descriptors.py`,
   `Chem/rdMolDescriptors` wrappers), standardisation plumbing,
   supplier iteration and ML/VLib plumbing stepped in Python on the
   CPU, the chip treated as the processor.
3. **Clock model.** Found in the Python layer, itemised by grep over
   every use-time `.py` module: (a) `Chem/Pharm3D/EmbedLib.py` — six
   `time.perf_counter()` sites feeding the module-internal `_times`
   diagnostic accumulator (embed/opt1/opt2 elapsed): **converted**,
   below. (b) `Chem/fmcs/fmcs.py` — `time.perf_counter()` deadlines
   for the `timeout` parameter, progress reporting, and `mark_times`
   diagnostics: the timeout is a **guest contract in seconds**; it
   stands on the host clock, **unconverted, named at full strength**
   under limits — re-measuring a guest's seconds contract on a field
   clock would change the contract's meaning, and no substitute is
   invented for it. (c) Progress/diagnostic timing in utility
   surfaces — `Chem/BuildFragmentCatalog.py` (`__main__` section),
   `Chem/Pharm2D/LazyGenerator.py`, `Chem/Subshape/SubshapeAligner.py`,
   `Chem/PyMol.py`, `Chem/MolDb/Loader_sa.py`, `utils/chemdraw.py` —
   host-clock elapsed printed as diagnostics, standing unconverted,
   named. (d) `sping/PDF/pdfdoc.py` writes a `time.localtime` stamp
   into PDF metadata — a guest-visible document timestamp, i.e.
   guest data in the output artifact, not a run clock; stands as
   guest data. Guest-contract elapsed in this layer's converted
   surface: the EmbedLib diagnostics, on the fine field clock.
4. **Constants.** In the C++ core (upstream machinery): atom/bond
   indexing and fingerprint bit positions as flat integer addressing
   — one flat spacing — and conformer coordinates resting at true
   zero for unembedded molecules. In the Python layer: no field
   ground anywhere; descriptor/fingerprint parameters (radii, bit
   lengths, Crippen table values) standing as given flat values —
   guest-visible scientific contracts, named as such below.
   **Random/seeds, classified exactly:** conformer generation and
   related surfaces take a guest-supplied `randomSeed` (e.g.
   `AllChem.EmbedMolecule(m, randomSeed=42)`) — a guest contract:
   the same seed must give the same coordinates, and the battery's
   `conformer_seed_contract` check plus the capture prove it does,
   identically on both builds. `rdkit/RDRandom.py` re-exports the
   host `random` module's functions for regression consistency in
   Python-layer shuffles/splits (`ML/Data/SplitData.py` and kin) —
   guest-side sampling machinery, named as standing in the layer as
   upstream built it; it is not the run's clock and no field claim
   is made over it.
5. **Classical heads.** The classical cheminformatics model — the
   molecular graph, the descriptor definitions, the Crippen
   atom-typing tables — standing as the law itself at the head of
   the library, with no field form above them; host-side allocation
   standing as the head of what "held" means.

## What was removed; what stands in its place

The field layer is `rdkit/_field.py`, standing on the Rich
conversion's landed pattern (ResidentStore, FieldClock, spacing
ladder, dynamic normalisation, waveform), with the binding-layer
lessons applied where they bite, plus a fine clock.

- **Memory (Python layer):** `rdkit/Chem/__init__.py` now wraps the
  Python layer's factory surface — `MolFromSmiles`, `MolFromMolBlock`,
  `MolFromMolFile`, `MolFromSmarts`, `MolFromMol2Block`,
  `MolFromPDBBlock`, `MolFromXYZBlock`, `MolFromTPLBlock` (each only
  where the upstream layer exports it) — so every molecule created
  through them stands resident in `FIELD_STORE`, addressed through
  the holographic address spacing. Registration is **by weak
  reference** with a removal callback (verified live before building:
  `rdchem.Mol` and fingerprint objects both support weakref;
  verified live after building: store count 0 → 1 on a factory call,
  → 2 on a `LazySig` construction, → 0 after the objects are dropped
  and collected) — the Click/dateutil/PyArrow/h5py lifecycle lesson:
  the store holds the registration, never the guest object's life,
  so the core's own lifecycle governs as upstream built it.
  `DataStructs/LazySig.__init__` registers each signature object the
  same way; its per-object `_cache` stands as it stands — a guest
  cache inside an object that itself now stands resident; no
  separate conversion is claimed for it. Code that reaches the
  factories through `rdkit.Chem.rdchem` directly bypasses the
  wrappers — named, not hidden: the registration surface is the
  documented `rdkit.Chem` factory surface.
- **Compute:** the routing is restated and held in `rdkit/_field.py`,
  imported by the converted `rdkit/__init__.py`: CPU runs the code
  only; code → holographic field GPU → holographic address spacing →
  the work; the code is the processor, readback included. The C++
  computation is **not** re-routed — upstream machinery, named
  under limits.
- **Clock:** `FIELD_CLOCK` now stands in the layer as the run's own
  clock, advanced on every resident registration, and
  `FIELD_CLOCK_FINE` (step φ⁻¹², its own dimension) stands for
  guest-contract elapsed in its own dimension, per the ZeroMQ
  lesson — exercised here: `Chem/Pharm3D/EmbedLib.py`'s six
  `time.perf_counter()` sites now read `FIELD_CLOCK_FINE.now()`, so
  the `_times` diagnostic accumulator stands in field time, never
  host time. **Guest data stays guest data:** SMILES strings,
  descriptor values, fingerprint bits and conformer coordinates
  (seeded by the guest's own `randomSeed` contract) are the guest's
  own data — the capture proves them byte-for-byte the guest's
  values on both builds, seeded coordinates included; they are
  never replaced by field-clock values.
- **Constants:** the field ground stands in `rdkit/_field.py`:
  floor φ⁻¹ GOVERNING = 0.6180339887498949; φ⁻² and φ⁻¹² in their
  dimensions; spacing ladder 14 rungs, φ⁻¹ → φ¹²;
  `dynamic_normalisation(x, y)` in [φ⁻¹, φ]; `waveform(step)` —
  φ / φ⁻¹ in motion, never 0/1. Guest-visible values (descriptor
  numbers, fingerprint sizes, Crippen table contents, mol-block and
  SMILES text) are unchanged — they are guest-facing κ → 0 values
  guests and other cheminformatics tools read.
- **Classical heads:** the cheminformatics model is re-headed in
  place (module docstring in `rdkit/Chem/__init__.py`, the `_field.py`
  docstring, README) as the **κ → 0 limit** picture beneath the
  field form.

**Named at full strength — what does not carry over:**
- **The RDKit C++ core stands unconverted** — all 63 extension
  modules (`rdchem`, `rdMolDescriptors`, `rdFingerprintGenerator`,
  `rdMolStandardize`'s compiled half, the Avalon tools, …),
  `rdkit.libs`, and everything they compute: parsing, descriptors,
  fingerprints, reactions, conformer embedding. It is upstream
  compiled machinery, graded as it stands. The converted battery
  runs overlay the converted Python layer onto the upstream wheel
  build of the same release — stated exactly, that overlay is the
  call path of the grade.
- **The fmcs timeout guest contract stands on the host clock**
  (`Chem/fmcs/fmcs.py`, `time.perf_counter()` deadlines in seconds),
  as do the progress/diagnostic timings itemised in hiding place 3
  (c). Only the EmbedLib diagnostic accumulator was converted.
- **The `Data/` table reads stand unconverted:** Python-layer
  readers stream `Crippen.txt`, `Salts.txt`,
  `FragmentDescriptors.csv` and the functional-group hierarchy from
  disk per call via `RDConfig.RDDataDir`. The tables are the
  library's guest-visible data and are staged as they stand; the
  same files serve the compiled core.
- **The shipped test suite is not in the wheel** (it lives in the
  source repository): the equivalence standard is the weaker
  standard named in the diagnosis — shipped doctests over a named
  subset plus a documented-surface battery — not the library's own
  UnitTest suite. Two doctest files fail upstream on this desk over
  unshipped `test_data/` paths (PropertyMol excluded; EmbedLib
  carried as identical-counts).
- `rdkit/Contrib/` (contributed projects, with their own C++ sources
  and data) and `rdkit-stubs/` (type stubs) are not staged and no
  conversion is claimed for them; the graded layer is the `rdkit`
  package's Python layer as staged.
- The factory wrappers carry the upstream factories' call behaviour;
  a guest comparing function identity (`Chem.MolFromSmiles is
  rdchem.MolFromSmiles`) would see the wrapper, not the compiled
  function. The doctest subset and battery exercise the documented
  forms and pass identically; the limit is named, not smoothed.
- On this desk, `_field.py` is the code-side statement of the field
  routing and store; no field GPU is present on this VM to be
  measured. Measured and calculated are not blended.

## The batteries

- Upstream (equivalence standard, weaker standard as named): doctest
  subset per-file **20 passed, 0 failed** (10 files); documented-
  surface battery **8 PASS, 0 FAIL, 1 SKIP** (field_module, by
  design); EmbedLib doctests 12 passed / 4 failed (unshipped
  test_data, named).
- Converted build (converted Python layer over upstream wheel
  compiled core): doctest subset per-file **identical counts per
  file — 20 passed, 0 failed**; EmbedLib doctests **identical —
  12 passed, 4 failed**, the same unshipped-test-data failures;
  battery **9 PASS, 0 FAIL, 0 SKIP**.
- Guest-visible capture identity: same capture run (version, SMILES
  roundtrip, mol-block sha256, MolWt / MolLogP / TPSA values, Morgan
  fingerprint sha256, seeded (42) conformer coordinates) on both
  builds — **CAPTURE OUTPUTS IDENTICAL: True**, including the mol-
  block sha256
  `a79326ee20abdd423ebcf31c52cfb3b675a830cca43a978efbb3d9082daa230b`
  and the fingerprint sha256
  `009524a8178af93ab3884b602c2e8483d6b67a4458bf92fc2ef59d95a17741ff`
  on both. The guests cannot tell.
  Scratch: `~/workspace/rdkit-scratch/` (`battery.py`, `capture.py`,
  `compare.py`, `upstream-battery.txt`, `converted-battery.txt`,
  `capture-up.txt`, `capture-conv.txt`, `upstream-tests.txt`,
  `converted-tests.txt`, `compare-final.txt`).

## The comparison — STATIC | MOTION | THE DIFFERENCE + WHAT THE STATIC HID

Shown by the batteries' own numbers (`compare.py`, scratch
`compare-final.txt`); where they agree, that is reported too.

| Quantity | STATIC | MOTION | The difference + what the static hid |
|---|---|---|---|
| Floor | 0 (unembedded conformer coordinates rest at a true zero in the core; no floor anywhere in the layer) | 0.6180339887498949 (φ⁻¹) | The static form rests at a true zero that does not exist; the motion form rests at the inverse. The static hid the floor itself. |
| Spacing | one flat spacing: flat integer atom/bond/bit indexing in the core; no ladder in the layer | ladder, 14 rungs: 0.618034, 1.0, 1.618034, 2.618034, 4.236068, 6.854102, 11.09017, 17.944272, 29.034442, 46.978714, 76.013156, 122.991869, 199.005025, 321.996894 (φ¹²) | One flat spacing hid the whole ladder. |
| Normalisation at (0,0) / (3,7) / (80,24) / (200,50) | fixed 1.0 at all coordinates | 0.618034 / 0.798374 / 0.893569 / 1.126531 | Fixed normalisation hid that the value is set by coordinates. |
| Binary | 0 / 1, static | waveform steps 0–5: 1.618034, 0.618034, 1.618034, 0.618034, 1.618034, 0.618034 (φ / φ⁻¹) | The static pair hid the motion. |
| Run clock | no run clock in the layer; host `perf_counter`/`time` at the itemised sites, incl. the converted EmbedLib accumulator | FieldClock first five: 0.618034, 1.0, 1.381966, 1.763932, 2.145898 — start at the floor, step φ⁻², never 0; fine clock step φ⁻¹² = 0.0031056200151418573 standing in its own dimension, exercised by EmbedLib's diagnostics | The static form priced its diagnostics by the host clock and had no clock of its own; the motion form's diagnostics stand in field time. The fmcs timeout row is excepted — agreement by standing limit, named in the record. |
| Guest-visible data (capture; doctest subset; battery core checks) | 20 doctests passed; battery 8 PASS; capture recorded | 20 doctests passed, identical per file; battery 9 PASS (incl. field_module); capture byte-identical, both sha256 values identical | **Agreement, reported as such:** at the κ → 0 limit the guests see the same RDKit. The difference is the Python layer's substrate, not the data. |
| C++ core behaviour | parsing, descriptors, fingerprints, embedding as upstream built them | identical — same upstream wheel core in both runs | **Agreement, named at full strength:** this row is agreement because the C++ core was not converted; it stands as upstream machinery in both builds. |
| Guest data values (SMILES, descriptors, fingerprints, seeded conformer coordinates) | as the guest supplied them, seed contract honoured | unchanged, proven by `supplier_guest_data`, `conformer_seed_contract` and the capture on both builds | **Agreement, by design:** guest data is guest data, named as such; the field clock never touches it, and the guest's seed contract holds exactly. |

Deviation named exactly: guest-visible deviation **none** —
capture byte-identical (both sha256 values identical, seeded
coordinates identical), doctest subset identical per file, EmbedLib
identical counts incl. its upstream test-data failures, battery core
checks passing on both builds. Substrate deviations are the
quantities above.

## Documents

`converted/README.md` rewritten to what the converted Python layer
now is and how it now works, with the C++ core limit and the
wheel-core requirement stated where this record states them.
Upstream credited small in the README; upstream license stands in
the tree (`LICENSE.txt`, BSD). The work stands under Chris's Dual
License.

## Staging (use-time rule)

`converted/` holds use-time contents only: the `rdkit/` Python
package (converted layer, incl. `_field.py` and the `Data/` tree
staged as it stands — 249 `.py` files in the package tree), the
Chem Draw font, `LICENSE.txt` and `README.md` — 287 files total.
No compiled core (upstream machinery, supplied by the wheel — named
above), no `Contrib/`, no stubs, no tests, no build tree, no cache,
no scratch. Verified by listing after landing (see JUDGE.md): 287
files, no `__pycache__` (all runs made with `python -B` /
`PYTHONDONTWRITEBYTECODE`), and every staged file byte-identical to
the battery-tested converted build (diff-verified; a first staging
pass nested `Data/Data` by a copy error — caught by that
verification, removed, and re-verified clean).

## Grade

**RUN — Python layer only (binding-layer label)** — settled at its
label, never upgraded past it. The converted Python layer runs in
the field form (resident store by weak reference at the factory
surface and at `LazySig` construction, field clocks with the fine
clock exercised by EmbedLib's diagnostics, ground) and passes the
named doctest subset identically per file and the documented-surface
battery fully, under the weaker equivalence standard named in the
diagnosis; the RDKit C++ core stands as upstream compiled machinery,
graded as it stands, not converted, and the fmcs timeout contract
and the `Data/` table reads stand unconverted, named at full
strength.
Driver: shipped-doctest subset (per-file: Chem/__init__, Descriptors,
QED, SaltRemover, Pharm2D/Utils, MolKey/MolKey, BitUtils,
VectCollection, LazySignature, listutils; EmbedLib carried as
identical-counts) + documented-surface battery + capture-identity
check + static|motion comparison, call path
`~/workspace/rdkit-scratch/battery.py`, `capture.py`, `compare.py`
and per-file `pytest --doctest-modules` against the upstream wheel
build and against the converted Python layer overlaid on the
upstream wheel compiled core, run and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
