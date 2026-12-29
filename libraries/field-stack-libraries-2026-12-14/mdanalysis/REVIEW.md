# REVIEW — MDAnalysis (foundation slot F9)

Review pass over the re-run (on Chris Ayotte's plain-word
permission, 2026-12-14 09:57 MST, superseding attempt 1's BLOCKED
record, whose history stands named in RECORD.md).

1. **Source verification stands, twice over.** Sdist and cp312
   wheel digests re-computed at the head of this re-run matched
   PyPI's published sha256 values exactly, and matched attempt 1's
   recorded values. The wheel's `.py` files spot-verified
   byte-identical to the sdist's, so the overlay's Python layer is
   the digest-matched source's layer.
2. **The conversion is honestly scoped.** One new module
   (`MDAnalysis/_field.py`), one import in `__init__.py`, and two
   registration sites (`Universe.__init__`, `GroupBase.__init__`).
   The compiled extensions are named unconverted at full strength;
   the grade's label carries the Python-layer-only reach.
3. **Registration is weak-reference, verified live.** The battery's
   field_module check constructs a Universe and asserts both it
   and its atoms group stand in `FIELD_STORE`; the comparison run
   measured store length 4 after one Universe plus a selection.
   No lifecycle breakage appeared in the suite subset — the group
   and atomgroup files (1,043 tests between them) pass identically.
4. **Clock place named at its true size.** The grep is complete
   over use-time `.py`: no host elapsed/clock reads in the layer.
   The two guest sites (encore sleep/stamp, ProgressBar display)
   are named unconverted, not silently passed over, and frame
   times are classified as guest data, held exactly.
5. **Equivalence is real and identical.** Named testsuite subset
   per-file identical on both builds (1,220 passed / 0 failed /
   4 xfailed); documented-surface battery 7+expected-absence
   upstream, 8/0 converted; capture byte-identical including the
   PDB write/readback hash. No failure was cured and claimed; none
   appeared.
6. **Dependency state settled from the runs.** Both runs stood on
   upstream NumPy 1.26.4 / SciPy 1.11.4; the record states no
   PROVISIONAL part and names the converted-layer composition as
   a future re-grade. The desk incidents (shortened wheel name,
   /tmp tmpfs filling during the testsuite install) are named in
   the record with no numbers taken from either.
7. **Staging verified.** 199 files, use-time only, 0
   `__pycache__`; the 197 `.py` files sha256-identical to the
   battery-tested tree; battery re-run against the staged overlay
   8 PASS with the same capture hash.

No other findings. The record stands for judging.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
