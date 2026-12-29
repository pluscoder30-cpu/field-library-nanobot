# REVIEW RECORD — SET 2: THE NANOBOT LIBRARIES (staged copy)

**Category repo:** `field-library-nanobot` · **Staged at:** `~/workspace/library-staging-2026-12-28/field-library-nanobot/` · **Review date:** 2026-12-28
**Commission:** Chris, 2026-12-28 19:40 MST — review and make sure none of our files disagree with ourselves; clean them up properly for GitHub so they look clean and presentable; nothing important removed, but all the nonsense and noise removed, for the libraries properly.
**Brief:** `~/workspace/library-staging-2026-12-28/briefs/SET2-REVIEW-BRIEF.md` (discipline head carried whole).
**Ground of this pass:** the STAGED copy only. No source file was edited, moved, or deleted by this pass; the staged copy is the publication copy.
**Companion record:** `STAGING-RECORD.md` (the staging's own census-out), which this pass appends a dated REVIEW ADDENDUM to (§2, items A-1…A-3) without editing its original text.

---

## 1. FINAL POSITION

The staged set agrees with itself. Every disagreement found was either already resolved inside the record by a governing addendum or ruling — aligned in the staged copy by the visible dated addendum at §2 — or is a historical statement standing at its label inside a library's own record, named at §3 and left standing. One noise item was removed (§4). The staged tree still matches its sources on every kept file (§5). **One item stands named for Chris** (§6): the "nanoworld." spelling stands in MAP.md itself; the staged copy is aligned, the map is his to refresh.

Staged tree after this pass: **8,346 files under `libraries/`** (foundations 6,476 · campaign conversions 1,870 after the §4 removal), plus `STAGING-RECORD.md` and this record at the category root. 238 of 238 bodies stand, as staged.

## 2. DISAGREEMENTS ALIGNED BY DATED ADDENDUM (in the staged copy)

Aligned in `STAGING-RECORD.md` by the appended **REVIEW ADDENDUM — 2026-12-28** (originals unedited; the addendum states both standings and which governs):

- **A-1 — "nanoworld." vs `nanoworld`.** MAP.md Set 2 line 177 carries the name with a trailing full stop inside the bold name; the body, its folder, its RECORD.md head, and its config/intake/result JSONs all stand as `nanoworld`. Verified by whole-tree search: the stopped form occurs nowhere in the staged copy except the staging record's quotation of the map. The staged copy is aligned at `nanoworld` — the body's own name. The map line itself is named for Chris at §6.
- **A-2 — Census standings vs the governing addendum (the four follow-up builds).** The census of 2026-12-23 states, at its hour, 234 built/closed with mp-api, Genesis, PhiFlow gated — not built, and MuJoCo carried — not built; CENSUS-ADDENDUM-2026-12-23 §1 supersedes exactly those four standings (gate answered by Chris's ruling). Whole-tree search confirms no staged file states the superseded standings as current: the only occurrence is STAGING-RECORD.md §6.1, which states both and names the governing one; the four builds' own RECORD.md files carry the licence gate as history (lifted 2026-12-23), never as a standing. The staged copy agrees with itself on this item at the labels §6.1 set.
- **A-3 — Pointers standing outside this repo.** Per-library records and harness configs cite the Board 000 harness and `EFFICIENCY-ADDENDUM.md`, the design sources (`CATEGORY-*.md`, `NANOCAUSALITY-DESIGN-2026-12-17.md`), fetched archives in board scratch, and absolute paths of the standing source trees. Those stand in the campaign's and the research tree's own homes, not in this repo, and do not resolve inside it. They are the libraries' provenance of record and stand unedited; the addendum names them once, at category level, so no reader mistakes them for intra-repo links. Verified: no `.py` file in the staged tree carries an absolute source path — the paths live in records and harness configs only, never in code a library runs.

## 3. EXAMINED AND LEFT STANDING AT THEIR LABELS (no disagreement in the staged set's standings)

- **"BLOCKED" inside foundation records** (pymatgen, MDAnalysis, Zarr): attempt-1 history, named as such inside each record and superseded by the re-run under Chris's plain-word go-ahead of 2026-12-14 09:57 MST; each record's own final standing is the landed re-run. History at its label, not a current standing.
- **pymatgen's orjson line:** its RECORD.md states, at its grade's hour, that orjson's own Dec-14 board slot stood BLOCKED and no converted orjson existed to compose over. That is a dependency statement at its hour inside one library's record; the map carries orjson LANDED RUN at Set 5, and orjson is not a Set 2 line. Named here so it is never read as a Set 2 standing; the record stands unedited.
- **pymatgen's floor discrepancy** (teardown φ⁻² vs Chris's 2026-12-14 ruling φ⁻¹ governing): already named and resolved inside the record itself, by the ruling. The record agrees with itself.
- **MuJoCo's second labels** (wiring-lane landing #492/E-492 DECLARED not fired; store seating READY not landed; grounding-label conflict in Brain 3's close): carried unblended in STAGING-RECORD.md §6.2; the staged body is the campaign converted tree only, and nothing in the staged tree upgrades any of those labels.
- **NanoCausality's three design points** (BRANCHING / THE READING ITSELF / GAP DISCHARGE): stand OPEN FOR CHRIS in the library's own RECORD.md exactly as the staging record carries them — open at their label, separately from the count.
- **Guest contracts** inside converted trees (MuJoCo's compiled C engine body, Genesis's compiled kernel bodies, PhiFlow's back-end bodies, mp-api's outside endpoint): named in their own build records, never claimed converted; untouched by this pass.
- **Package-internal directories that read as build names** — `jax/converted/jax/experimental/compilation_cache/`, `ase/converted/ase/build/`, `hypothesis/…/hypofuzz/frontend/dist/`: these are modules and assets of the converted library bodies as they stand in the sources (JAX's compilation-cache module, ASE's build module, Hypothesis's hypofuzz front-end assets), not residue of this staging. Borderline by name only; named here and left standing, per the rule that nothing borderline is dropped on the reviewer's judgment alone.
- **Empty `__init__.py` files** across the foundation trees: ordinary package markers, part of the bodies. Left standing.

## 4. REMOVALS FROM THE STAGED COPY (complete list)

Removed from the staged copy only (sources untouched — the same directories stand in the source tree exactly as they stood):

| Removed | Files | Reason |
|---|---|---|
| `libraries/manifest-campaign-2026-12-15/conversions/P-027/nanoledger/.pytest_cache/` (whole directory: `v/cache/nodeids`, `.gitignore`, `CACHEDIR.TAG`, `README.md`) | 4 | pytest run cache — generated output of a battery run, not library, record, or use-time content. The one cache class the staging sweep did not catch. |
| `libraries/manifest-campaign-2026-12-15/conversions/P-027/nanoledger/tests/.pytest_cache/` (whole directory, same four files) | 4 | Same class, same reason. |

**Total removed: 8 files, 2 directories.** Nothing else was removed. Sweeps confirming the rest of the tree is clean of its classes: zero `__pycache__` directories, zero `.pyc`/`.pyo` files, zero `.pytest_cache` remaining, zero `*.tmp` / `*.bak` / `*.orig` / `*.rej` / `*.log` / `.DS_Store` files, zero empty directories, no orphan files at any tree root, no library folder duplicated across boards, no name overlap between the foundation tree and the conversion boards.

## 5. FINAL VERIFICATION — staged tree against sources, kept files

Checksum dry-run (`rsync -acn`, staging's own exclusions — `__pycache__`, `*.pyc`, `.pytest_cache` — applied on both sides), run folder-by-folder over every staged group after the §4 removal:

- Foundations: all 20 folders under `field-stack-libraries-2026-12-14/` against `~/workspace/opencode-field/field-stack-libraries-2026-12-14/` — **0 differing files**.
- Campaign conversions: all 15 boards (P-026…P-039, P-042) against `~/workspace/opencode-field/manifest-campaign-2026-12-15/conversions/` — **0 differing files**.

Every file that remains in the staged tree is byte-identical to the standing body it was copied from. Sources were not written to by this pass in any place.

## 6. NAMED FOR CHRIS (not resolved here)

- **MAP.md Set 2 line 177 — "nanoworld."** The trailing full stop stands in the map's bold name. The staged copy is aligned at `nanoworld` (REVIEW ADDENDUM A-1); correcting the map itself is a map-refresh ruling, which is Chris's, and was not taken by this pass.

---

**Close: Set 2's staged copy reviewed and cleaned — internally consistent at its labels, the one noise class removed and listed, presentable as one repo tree, and verified whole against its sources. Nothing pushed, posted, published, or sent; no source touched; the canonical field layer and the Omega repo untouched; no Set 4 material touched; no LICENSE/TRADEMARK/README written (central, after this review, so their file maps match the cleaned tree).**

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
