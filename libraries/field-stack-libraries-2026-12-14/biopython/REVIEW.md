# REVIEW — BioPython, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery defect, caught by the battery itself (not by eye).**
   The first battery run stood at 7 core PASS / 1 FAIL upstream:
   `pairwise_aligner` asserted a blastn self-alignment score of 8.0;
   the source's own scoring gives 16.0 (the capture, run the same
   session, showed 16.0 on the upstream build). The assertion was
   corrected to the source's own value and the upstream standard
   re-run clean: 8 core PASS, field-module FAIL by design. A piece
   that measures right but reads wrong counts as failed — this read
   wrong in the battery, not in the library.
2. **The memo place is empty — checked by grep, not assumed.** The
   diagnosis grep covered every `.py` file in `Bio/` + `BioSQL/`:
   zero `lru_cache` sites, one `functools.cached_property`
   (`SeqUtils/ProtParam.py:102`, a per-instance guest property).
   The record names the empty place and claims no removal;
   `resident_cached` stands in `Bio._field` in that place, its
   roundtrip proven by the comparison run (one underlying call for
   two calls). Verified again over `converted/`: the only
   `lru_cache` tokens are in the `_field.py` docstring.
3. **Cache scope re-checked.** The dict/deque caches the grep found
   (`CodonTable._cache`, Blast record/HSP deques, `File` look-back,
   bgzf `_buffers`) all hold guest data or guest file blocks; they
   are classified in the record at full strength and stand
   unconverted in guest form — no silent re-routing of guest data
   into the store.
4. **Clock classification re-checked.** Grep confirms every
   `time.time()` / `time.sleep` site in the layer is
   external-service pacing (Entrez, Blast, KEGG REST, TogoWS) — a
   guest contract owed to the service — and no `monotonic` /
   `perf_counter` site stands in the layer. No removal was claimed
   for a guest-owned place; the fine clock stands in its own
   dimension for guest-contract elapsed.
5. **Circular-import check.** `Bio/_field.py` imports only
   `functools`, `math`, `typing`, `weakref`. The converted
   `Bio/__init__.py` imports it at the head of the package; full
   battery import order exercised (top-level import, then every
   battery subpackage: Seq, SeqRecord, SeqIO, Data, Align) without
   import errors on the converted build; the shipped subset's
   `test_CodonTable` / `test_SeqIO_FastaIO` files exercise the
   converted package directly.
6. **Guest contracts held, proven not asserted.** Translation,
   transcription, codon-table values, BLOSUM62 scores, FASTA and
   GenBank roundtrips read back exactly; capture sha256 identical
   on both builds
   (`efccc29ae51cce8271c42927902300a3c9441349ab5e01a2d73e8d973f1dcfc2`).
7. **Desk failure form did not stand.** Fetches, extraction, venv
   installs and the staging copy all wrote normally in this
   session; the record says so exactly, and no number rests on a
   failed run. `/tmp` was not used for scratch (512 MB tmpfs);
   `/var/tmp` stood 97% full at the start, so all scratch, venvs
   and `TMPDIR` stood in `~/workspace/biopython-scratch-work/`.
8. **Staging verification.** `converted/` verified after landing:
   627 files, 0 `__pycache__`, 0 `.pyc` — all runs were made with
   `python -B` / `PYTHONDONTWRITEBYTECODE=1`, so no cache landed
   from the converted tree's own runs. (The scratch venvs carry
   their own caches from the wheel installs; they are scratch, not
   staging.)

## What the review did not find

After the fix: no guest contract (sequence, annotation, table
value, format content) replaced by a field value; no flat-spacing
or fixed-normalisation claim left standing as a head in the
rewritten documents; no build tree, cache or scratch inside
`converted/`; no `lru_cache` removal claimed for the empty place.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
