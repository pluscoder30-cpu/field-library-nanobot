# REVIEW — pymatgen (pymatgen-core), review pass

Reviewer pass over this job's own work, before judging. The job is
the re-run of attempt 1's BLOCKED record, carried under Chris
Ayotte's plain-word go-ahead of 2026-12-14 09:57 MST — the
unblocking condition the attempt-1 notice itself named.

## Findings

1. **The go-ahead governs, and is recorded as governing.**
   RECORD.md names the go-ahead, its date/time, and that it is the
   notice's own unblocking condition, at the head of the attempt
   history. The re-run used only the verified route attempt 1
   recorded (exact sdist/wheel URLs from PyPI metadata); attempt
   1's scratch copies were not used — the artifacts were re-fetched
   fresh into `~/workspace/pymatgen-scratch2/` and both digests were
   computed and matched exactly **before** any processing. No
   execution-risk notice attached to any result in this session,
   and no EPERM write failure stood.
2. **Digest claims are this session's own.** Unlike attempt 1 —
   where the computed lines arrived inside the noticed result and
   were correctly not relied upon — this record's computed sha256
   values were produced by a clean `sha256sum` run in this session
   and match the published digests character-for-character (sdist
   `0b037bd8…795d71`, wheel `975b752c…fc8fe1`, both). The wheel↔sdist
   cross-check (204 `.py` files byte-identical, 0 differing) ties
   the overlay wheel to the verified sdist.
3. **The equivalence standard is named at its true size.** Neither
   artifact ships a test suite; the record does not dress the
   documented-surface battery up as one. It follows the Rich form
   and names the battery as the weaker standard, with the member
   scan stated (no test files; only `util/testing.py`). Battery
   counts are as run: upstream 9 PASS / 0 FAIL / 1 SKIP
   (field_module by design), converted 10 PASS / 0 FAIL, staged
   re-run 10 PASS. Capture byte-identical on both builds, CIF and
   JSON sha256 quoted.
4. **Dependency state settled from the source, not borrowed.**
   ASE's answer was not imported: the record settles it from what
   the graded runs actually stood on — upstream NumPy 2.5.5 /
   SciPy 1.18.1 and upstream wheels of all other declared
   dependencies — and names the orjson point explicitly (declared
   dependency, its own slot BLOCKED, both runs on upstream orjson,
   no converted orjson exists, so no part is PROVISIONAL on it).
   `pymatgen/io/ase.py` is named as an optional interface outside
   the grade's call path.
5. **Conversion reach is honest.** Eleven memo sites are named
   individually with their maxsize forms; the remaining caches
   (per-instance `cached_property`, method-level `lru_cache`s,
   monty `@cached_class`, and the module-level caches in
   enumlib/vasp/bandstructure surfaces) are named as standing
   unconverted rather than silently omitted. The three Cython
   modules stand as upstream compiled machinery at the
   binding-layer label. Registration sites are exactly three
   (IStructure — covering Structure through its super() call —
   Lattice, Composition), all weakref-verified live before use.
6. **Clock classification is exact.** The centre is named
   near-empty at its extent, and the four residue families are
   classified individually; the BoltzTraP `perf_counter` timeout is
   classified as a guest contract in host seconds and left as the
   guest set it — not silently re-measured on the fine clock (the
   ZeroMQ lesson cuts the other way here: that contract bounds an
   external program in the guest's own units). The fine clock is
   named as standing ready, not exercised — the h5py form, not
   dressed up.
7. **Battery defects found during the run were the battery's, and
   are not in the numbers.** Three first-run battery failures were
   wrong expectations in the battery script itself (formula string
   `Fe2 O1`, a two-site Na/Cl cell being Pm-3m not Fm-3m, a float
   lattice length) — each was corrected against the upstream build's
   actual documented behaviour and the corrected battery was run on
   **both** builds, so the standard is symmetric. The staged-tree
   first re-run failed on `coord_cython` import because the staged
   tree carries no `.so` by design; the re-run was then done in the
   campaign's standing overlay form (staged layer over the wheel
   build), 10 PASS, capture identical — the failure and its cause
   are named in the record's grade driver, not hidden.
8. **Staging verified.** `converted/` holds 292 files (205 `.py`
   incl. `_field.py`, 85 package data files, LICENSE, README.md),
   0 `__pycache__`, diff-identical to the battery-tested build tree
   for every staged file. No `.so`, no Cython sources, no build
   machinery — use-time only, with the wheel-supply of the compiled
   modules named in the record and README.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
