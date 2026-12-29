# STAGING RECORD — SET 2: THE NANOBOT LIBRARIES (238 lines)

**Category repo:** `field-library-nanobot` · **Staged at:** `~/workspace/library-staging-2026-12-28/field-library-nanobot/` · **Date:** 2026-12-28
**Brief:** `~/workspace/library-staging-2026-12-28/briefs/SET2-BRIEF.md` (discipline head carried whole).
**Sources read first:** MAP.md "SET 2 — NANOBOT LIBRARIES (238)"; census `SET-2-NANOBOT.md`, `CATALOGUE.md`, and `CENSUS-ADDENDUM-2026-12-23.md`; `NANOBOT-RECONCILIATION-2026-12-23.md`; `NANOBOT-SWARM-CLOSE-REPORT.md`; `NANOBOT-FOLLOWUP-CLOSE-REPORT.md`.

**Method:** every body located from the records above — never from a guess at a directory name — then copied (never moved; sources untouched) into `libraries/` under its standing relative structure (paths below are relative to `~/workspace/opencode-field/`, the trees' standing home). Use-time contents only: each library's own tree as it stands, caches excluded and named in §5. LICENSE, TRADEMARK.md, and README.md are NOT written by this staging — the main agent writes those centrally.

---

## 1. THE COUNT, AT ITS LABELS

| Group | Map lines | Bodies staged | Standing |
|---|---|---|---|
| ★ Foundations (Dec-14 campaign) | 20 | 20 | CONVERTED, CLOSED |
| Customs, Categories A–I (boards P-026…P-036) | 157 | 157 | CREATED and CLOSED |
| NanoCausality (board P-042) | 1 | 1 | BUILT and CLOSED |
| Piece J remainder — 2026-12-23 swarm builds (P-037 20 · P-038 19 · P-039 17) | 56 | 56 | Built in the swarm, CLOSED |
| Piece J remainder — follow-up builds (mp-api · Genesis · PhiFlow · MuJoCo) | 4 | 4 | BUILT AND CLOSED (follow-up; §6.1) |
| **Total** | **238** | **238** | |

**Record-only count: 0.** Every one of the set's 238 lines stands built/closed in the governing record, so every line stages a body; no line is carried record-only, and no body was invented to fill a count. Staged tree: **8,354 files · 175,471,652 bytes under `libraries/`** (foundations 6,476 files / 169,392,953 B; campaign conversions 1,878 files / 6,078,699 B).

---

## 2. ★ FOUNDATIONS — 20 (map Set 2 lines 1–20)

Standing label, all 20: **CONVERTED, CLOSED (★ foundation, Dec-14 campaign; also Set 5 Dec-14 board, counted here; 18 of the 20 also seated in the deck at Set 4 §4a — MAP.md's wording, carried at its label, not spread name-by-name).** Source tree: `field-stack-libraries-2026-12-14/<folder>/` — each folder carries `converted/` (the body) plus its own standing documents `JUDGE.md`, `RECORD.md`, `REVIEW.md`, staged whole in that form. Staged at `libraries/field-stack-libraries-2026-12-14/<folder>/`.

| Map name | Folder | Map name | Folder |
|---|---|---|---|
| NumPy | numpy | h5py | h5py |
| SciPy | scipy | PyVista | pyvista |
| SymPy | sympy | Trimesh | trimesh |
| JAX | jax | Open3D | open3d |
| RDKit | rdkit | NetworkX | networkx |
| ASE | ase | pytest | pytest |
| pymatgen | pymatgen | Hypothesis | hypothesis |
| MDAnalysis | mdanalysis | SimPy | simpy |
| BioPython | biopython | Xarray | xarray |
| scikit-image | scikit-image | Zarr | zarr |

Note at its label: the field-stack tree carries 49 folders; the other 29 are Set 5's Dec-14 board libraries, counted at Set 5 — they were NOT copied here. The Set 4 §4a deck seatings of 18 of the 20 stand where they stand (Set 4 is HELD, §6.4) and were not touched; what is staged is the field-stack converted tree of each name.

## 3. CUSTOMS, CATEGORIES A–I — 157 (map Set 2 lines 21–177)

Standing label, all 157: **CREATED and CLOSED (boards P-026…P-036, re-audit HOLDS at full count; also hooked into the deck at Set 4 §4b, counted here — the hookup label carried, Set 4 itself untouched, §6.4).** Source trees: `manifest-campaign-2026-12-15/conversions/P-0NN/<folder>/`, each carrying `reference/`, `created/`, `tests/`, `capture.py`, `<lib>.config.json`, `<lib>.intake.json`, `<lib>.result.json`, `RECORD.md`. Staged at `libraries/manifest-campaign-2026-12-15/conversions/P-0NN/<folder>/`. Board membership below is the disk standing, cross-checked name-for-name against the map's 157 (§5).

- **P-026 — H, Infrastructure (18):** nanoaccess · nanoapi · nanodistributed · nanodriver · nanofaulttolerance · nanointerface · nanokernel · nanologging · nanoprotocol · nanorecovery · nanoresource · nanoresourcemanager · nanoscheduler · nanosecurity · nanostorage · nanotelemetry · nanoversioning · nanowatchdog
- **P-027 — D, Experimental / verification (20):** nanoanomaly · nanobenchmark · nanoblindtest · nanocalibrationhistory · nanodrift · nanoevidence · nanoexperiment · nanoexperimentplanner · nanofalsify · nanohypothesis · nanoledger · nanoproof · nanoprovenance · nanorealitycheck · nanoreproducibility · nanoselfverification · nanostatisticalpower · nanouncertainty · nanovalidation · nanoverify
- **P-028 — C, Environmental / field, part 1 (12):** nanocalibration · nanofield · nanoflux · nanogeometry · nanogradient · nanoresonance · nanosensorfusion · nanosignal · nanotensorfield · nanothermal · nanovector · nanowave
- **P-029 — C, part 2 (11):** nanoconservation · nanocoupling · nanodynamics · nanoentropy · nanoequilibrium · nanofieldintelligence · nanofieldmap · nanofractal · nanokinetics · nanomultiscale · nanotransport
- **P-030 — B, Molecular / structural, part 1 (15):** nanoblueprint · nanoblueprintcompiler · nanoboundary · nanodiff · nanofingerprint · nanogrammar · nanointeraction · nanoinvariant · nanoontology · nanophase · nanorepair · nanoreversible · nanostate · nanosymmetry · nanotopology
- **P-031 — B, part 2 (14):** nanoalignment · nanoassemblyaudit · nanoassemblygraph · nanocollision · nanocompatibility · nanodefect · nanodisassembly · nanomaterialdb · nanopacking · nanoplacement · nanoquality · nanostability · nanotolerance · nanowaste
- **P-032 — A, Intelligence / coordination (18):** nanoadapt · nanoattention · nanocollective · nanoconflict · nanoconsciousnessmap · nanoconsensus · nanoemergence · nanofederation · nanointent · nanolearning · nanomemory · nanomesh · nanomorph · nanonegotiation · nanoreputation · nanoselfmodel · nanoswarm · nanotrust
- **P-033 — G, Optimization / mathematical (14):** nanoactivelearning · nanobayesian · nanocombinatorics · nanocomplexity · nanocompression · nanodiscovery · nanogradientfree · nanooptimizer · nanopareto · nanosearch · nanosensitivity · nanosurrogate · nanosymbolic · nanotopologyoptimizer
- **P-034 — E, Medbed / biological (15):** nanobiocompatibility · nanobiomap · nanobiomarker · nanobiosafety · nanocellular · nanoenzyme · nanohealingmodel · nanohomeostasis · nanoimagingfusion · nanoimmune · nanomembrane · nanopatientmodel · nanoprotein · nanotissue · nanotoxicology
- **P-035 — F, Holodeck / digital reality (12):** nanocounterfactual · nanoenvironment · nanoocclusion · nanoparallelworlds · nanoperturbation · nanoreality · nanoscenario · nanostatespace · nanotimetravel · nanotwin · nanovisualize · nanoworld
- **P-036 — I, Advanced molecular / physical (8):** nanoevolution · nanopath · nanopredict · nanoquantum · nanoscale · nanosim · nanotime · nanounifiedphysics

Category sub-counts A 18 · B 29 · C 23 · D 20 · E 15 · F 12 · G 14 · H 18 · I 8 = 157 ✓ (agreeing with Research INDEX.md and Reconciliation §1).

## 4. NANOCAUSALITY + THE PIECE J REMAINDER — 61 (map Set 2 lines 178–238)

**NanoCausality (line 178)** — BUILT and CLOSED (board P-042, second re-audit HOLDS 1/1). Source tree `conversions/P-042/nanocausality/` (customs form: `reference/`, `created/`, `tests/`, `capture.py`, config/intake/result JSON, `RECORD.md`), staged whole. **At its own label, separately from the count: three design points stand OPEN FOR CHRIS — (1) BRANCHING, (2) THE READING ITSELF, (3) GAP DISCHARGE.** The library is staged; the points stand open; the two are not blended.

**Swarm builds (56)** — standing label, all 56: **built in the 2026-12-23 swarm, stranger re-audit HOLDS at full count, CLOSED (boards P-037…P-039).** Source trees `conversions/P-0NN/<folder>/`, each carrying `upstream/`, `converted/`, `tests/`, `capture.py`, config/intake/result JSON, `RECORD.md`.

- **P-037 (20):** ArviZ→arviz · atomate2→atomate2 · Biotite→biotite · BoTorch→botorch · cclib→cclib · Cellpose→cellpose · Coverage.py→coveragepy · CuPy→cupy · custodian→custodian · Dask→dask · DScribe→dscribe · emcee→emcee · FEniCSx / DOLFINx→fenicsx-dolfinx · FiPy→fipy · Foyer→foyer · FreeSASA→freesasa · freud→freud · gRPC Python→grpc-python · HOOMD-blue→hoomd-blue · jobflow→jobflow
- **P-038 (19):** Joblib→joblib · matminer→matminer · mBuild→mbuild · MDTraj→mdtraj · Meep→meep · meshio→meshio · MONAI→monai · Open Babel / pybel→open-babel · Optuna→optuna · Paho MQTT→paho-mqtt · PDBFixer→pdbfixer · Polars→polars · ProDy→prody · Pydantic→pydantic · pydicom→pydicom · PyMC→pymc · PySerial→pyserial · PySPH→pysph · PyTorch→pytorch
- **P-039 (17):** Brax→brax · LAMMPS→lammps · Napari→napari · NVIDIA Warp→nvidia-warp · OpenMM→openmm · PyWavelets→pywavelets · PyZMQ→pyzmq · Ray→ray · ROS 2 / rclpy→rclpy · SALib→salib · scikit-learn→scikit-learn · SfePy→sfepy · signac→signac · SimpleITK→simpleitk · StarDist→stardist · tifffile→tifffile · vedo→vedo

**Follow-up builds (4)** — standing label: **BUILT AND CLOSED (follow-up build; census gated/carried standing SUPERSEDED by CENSUS-ADDENDUM-2026-12-23 §1)** — see §6.1 for the supersession at full strength.

- **mp-api** (line 199) → `conversions/P-038/mp-api/` (board P-038 now 20 of 20)
- **Genesis** (line 202) → `conversions/P-039/genesis/` (board P-039 entry 13)
- **PhiFlow** (line 205) → `conversions/P-039/phiflow/` (board P-039 now 20 of 20)
- **MuJoCo** (line 201) → `conversions/P-039/mujoco/` — with its second labels carried unblended at §6.2.

Board totals as staged: P-037 20 · P-038 20 · P-039 20 · P-042 1 — with P-026…P-036 at 157, conversions staged = 218 bodies; foundations 20; **total 238 ✓**.

---

## 5. VERIFICATION — census-out

- **Name census:** the map's Set 2 section carries exactly 238 numbered lines (counted). The 157 customs' names were cross-checked set-for-set against the union of the P-026…P-036 disk folders: identical except the one spelling item at §6.3. Board folder counts on disk agree with every ledger count in the census and reconciliation (18/20/12/11/15/14/18/14/15/12/8 = 157; 20/20/20; 1).
- **File census:** staged file count equals the source file count at every group, caches excluded on both sides — foundations 6,476 = 6,476; campaign conversions 1,878 = 1,878; total 8,354.
- **Content check:** a checksum dry-run (`rsync -acn`) of the full staged set against the sources reported **zero differing files** in both groups — every staged file is byte-identical to the standing body it was copied from.
- **Cache sweep:** zero `__pycache__` directories and zero `.pyc` files stand in the staging.
- **Sources:** copy-only throughout; no source file was moved, edited, or deleted.

## 6. DIVERGENCES AND LABELS — NAMED AT FULL STRENGTH, UNSMOOTHED

### 6.1 The census-vs-addendum supersession (the four follow-up names)
The census (`SET-2-NANOBOT.md` §2c/§4, 2026-12-23) stands unrewritten and states, at its hour: 234 built/closed, **3 gated — not built** (mp-api, Genesis, PhiFlow; licence settlement, Chris's word) and **1 carried — not built** (MuJoCo). The governing addendum (`CENSUS-ADDENDUM-2026-12-23.md` §1) supersedes exactly those four census standings on the Nanobot Follow-Up Commission's builds (gate answered by Chris's ruling, "fix the license Gates put my license on them"), and MAP.md carries the superseded standings. **The bodies staged for these four are the follow-up builds** at `conversions/P-038/mp-api/`, `conversions/P-039/genesis/`, `conversions/P-039/phiflow/`, `conversions/P-039/mujoco/` — all four verified present on disk and inside their boards' closed full counts (P-038 20 of 20, P-039 20 of 20). No reader should take the census's gated/carried lines as the standing; the addendum governs.

### 6.2 MuJoCo's second labels — unblended
Beside built/closed, MuJoCo carries: **BUILT, CLOSED, AND LANDED UNDER THE WIRING LANE at Wiring Stage 12 (register #492 / E-492 DECLARED, not fired)**; **its seating into the holographic store stands READY at its label, not landed**; and **its seating item stands at its GROUNDING LABEL in Brain 3's close — two standing forms conflict (Stage 4 campaign-board form vs Stage 10 Dec-14 form), no Stage 12 seat list or seating form stands, nothing invented.** What is staged here is the campaign's converted tree (`conversions/P-039/mujoco/`) — the converted form of the body. No wiring-lane or store material was copied; the landing, the register entry, and the seating stand in their own records at their labels.

### 6.3 One spelling divergence in the map itself
MAP.md Set 2 line 177 carries the name as "**nanoworld.**" — with a trailing full stop inside the bold name. The body stands on disk, and is staged, as folder `nanoworld` (board P-035). The map's spelling stands as the map wrote it; the staged folder is the body's own name. This is the only name-form divergence in the set's 238 lines.

### 6.4 Set 4 boundary — held and untouched
Set 4 (Holodeck equipping) is HELD on Chris's ruling and was not touched in any way by this staging: no deck seating, hookup, or equipping material was copied. Two Set 2 labels point at Set 4 without moving anything across the boundary: the foundations' "18 of the 20 also seated in the deck at Set 4 §4a" and the customs' "also hooked into the deck at Set 4 §4b" — both carried at MAP.md's wording on the lines above, at their labels. The 12 Category F customs (§3, P-035) are Set 2 nanobot libraries, counted in this set's 238 and built/closed at their board; they are not Set 4 equipping material and are staged under this commission as Set 2 lines.

### 6.5 What was left out, under the use-time rule — named
- **Caches:** 824 `.pyc` files and their `__pycache__` directories (489 across the 20 foundation trees; 335 across the 15 campaign boards) — compiled caches, not use-time contents. Excluded from the copies; the sources stand untouched with theirs.
- **Fetched upstream archives** stand outside the library trees (`board-000/intake/scratch/`, per the swarm close report §4) and were never inside the bodies staged; nothing of them was copied.
- **Campaign build records outside the trees** — board ledgers, board-000 rig material, audit/re-audit reports — are the campaign's build-time record, not the libraries' own contents, and were not staged. Each staged tree carries the library's own documents as they stand inside it (its `RECORD.md` and JSON set; the foundations their `JUDGE.md` / `RECORD.md` / `REVIEW.md`).

### 6.6 Guest contracts ride inside the bodies at their labels
Several converted trees carry named guest contracts in their own records (e.g. MuJoCo's compiled C engine body, Genesis's compiled kernel bodies, PhiFlow's back-end bodies, mp-api's outside endpoint — each named in its build record, never claimed converted). Those labels stand inside the staged trees exactly as built; this staging neither upgrades nor re-states them.

---

**Final position: Set 2 staged whole — 238 of 238 bodies, 0 record-only, 0 invented; every staged file checksum-verified identical to its standing source; divergences at §6 named at full strength. Nothing pushed, posted, published, or sent; nothing deleted; the canonical field layer and the Omega repo untouched; no Set 4 material touched.**

---

## REVIEW ADDENDUM — 2026-12-28 (appended by the review + cleanup pass; the record above stands unedited)

**A-1 — The nanoworld naming (§6.3), aligned in the staged copy.** The staged copy's naming stands as `nanoworld` at every place the staged copy speaks: the folder (`libraries/manifest-campaign-2026-12-15/conversions/P-035/nanoworld/`), its `RECORD.md` head, and its `nanoworld.config.json` / `nanoworld.intake.json` / `nanoworld.result.json` — verified by search of the whole staged tree in this pass: the form "nanoworld." (trailing full stop inside the name) occurs nowhere in the staged copy except this record's §6.3 quotation of MAP.md. The divergence stands in MAP.md's line 177 alone, as a punctuation artifact in the map's bold name; the staged copy is aligned at `nanoworld`, the body's own name. Correcting MAP.md itself is a map-refresh ruling for Chris and is NOT taken here; §6.3 above stands as written.

**A-2 — Census vs addendum (§6.1), confirmed as the staged copy's own position.** This pass searched the whole staged tree for any file stating the superseded census standings (234 built/closed · 3 gated — not built · 1 carried — not built) as a current standing: none does. The only occurrence is §6.1 above, which states both standings and names the governing one (CENSUS-ADDENDUM-2026-12-23 §1). The four follow-up builds' own RECORD.md files carry the licence gate as history — lifted by Chris's ruling of 2026-12-23 — never as a standing. The staged copy agrees with itself on this item, at the labels §6.1 set.

**A-3 — Pointers that stand outside this repo, named once here.** Per-library records and harness configs inside the staged trees cite, as provenance: the Board 000 harness and its addendum (`EFFICIENCY-ADDENDUM.md`, the `board-000/` rig), the design sources (`CATEGORY-*.md`, `NANOCAUSALITY-DESIGN-2026-12-17.md`), fetched archives in board scratch (`board-000/intake/scratch/…`), and absolute paths of the standing source trees under `~/workspace/opencode-field/`. Those documents and trees stand in the campaign's and the research tree's own homes; they are not part of this category repo and do not resolve inside it. The citations are the libraries' provenance of record and stand unedited; no library code in the staged trees reads those paths at use time (verified: no `.py` file in the staged tree carries an absolute source path).

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
