# REVIEW — NetworkX, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **First capture pair differed — in Lukes partitioning only.**
   Converted capture's Lukes line differed from upstream's; every
   other line was identical. Investigation: `lukes.py:84` chooses its
   root with unseeded `random.choice` — no seed parameter exists.
   Re-running the *upstream* capture reproduced differing Lukes
   lines on the upstream build itself, proving the difference is
   upstream guest randomness, not a conversion deviation. Fix at the
   capture level: the capture fixes a guest seed
   (`random.seed(1234)`) before the Lukes call — a guest contract the
   capture is entitled to set — after which the captures are
   byte-identical. The underlying fact is carried to RECORD.md at
   full strength: Lukes' unseeded root choice stands unconverted,
   because there is no seed contract in that function to hold.
2. **`resident_cached` argument-form bug (caught before any run).**
   The first draft of `_field.resident_cached` carried a dead
   conditional that misread the `@resident_cached(None)` form used by
   `nonisomorphic_trees`. Removed before the conversion script ran;
   the landed form handles bare, `(None)`, and `(SIZE)` call forms,
   and the battery's Lukes / tree checks plus both suites' files for
   those modules pass on it.
3. **Weak-reference holding for cached views.** The standing lesson
   (Click/dateutil line) is that resident-held cached objects are
   held BY WEAK REFERENCE. `ResidentCachedProperty` therefore puts
   only a `weakref.ref` (or, where a view type does not support weak
   references, an address entry) into `FIELD_STORE`; the guest-visible
   value itself lives in the instance `__dict__` exactly where the
   classical `cached_property` and the graph classes' resetter
   descriptors expect it. Verified by the battery's
   view-identity-and-reset check and by test_graph / test_digraph /
   test_reportviews passing unchanged (246 reportview tests).
4. **Circular-import check.** `networkx/_field.py` imports only
   stdlib (`functools`, `math`, `weakref`, `typing`). The graph
   classes import it at module level during `networkx/__init__`
   execution; `_clear_cache` imports `field_step` lazily inside the
   function. Full import, battery import order, and all 14 suite
   files exercised without import errors on Python 3.12.3.
5. **Desk scratch failure, honestly scoped.** `/var/tmp` stood at
   95–97% full and `/tmp` reached 100% during this job (other
   campaign jobs' scratch). The venv and scratch were rebuilt at
   `~/workspace/nx-scratch-work/` and every battery was run from
   there; the digest verification had already completed in
   `/var/tmp` scratch before the move and its numbers are recorded
   in RECORD.md. No `Operation not permitted` write failure and no
   execution-risk notice appeared in this session.
6. **Interface intact.** No public name removed or re-signed:
   `cached_property` sites keep their name (the field class is
   imported under it); `__networkx_cache__` keeps its name, dict
   readings and `= None` disabling standing; `lru_cache` sites keep
   their name and bounds through the `resident_cached as lru_cache`
   alias. Suite per-file counts identical on both builds (1031).

## What the review did not find

After the fixes: no `from functools import cached_property` or
`lru_cache` remains in the converted graph classes, `kcomponents`,
`nonisomorphic_trees` or `lukes` (the remaining `@cached_property`
tokens in those files resolve to the field import); no
flat-spacing or fixed-normalisation claim left standing as a head in
the rewritten README; no build tree, cache or scratch inside
`converted/` (verified: 601 files, 0 `__pycache__` / `.pyc`).

Named and carried, not "not found": the dispatch machinery,
`_cached_doc`, backend registry/config and the adjacency/attribute
dicts as guest data stand classical/guest in the converted tree, at
the strength RECORD.md states.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
