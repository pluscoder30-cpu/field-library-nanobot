# JUDGE — Zarr (board position 19; also foundation slot F16, landed by reference)

Judge verdict on the re-run, under Chris Ayotte's plain-word go-ahead
(2026-12-14 09:57 MST) superseding attempt 1's BLOCKED verdict, which
remains named in RECORD.md's attempt history.

**Verdict: RUN — settled at its label.**

The source route was carried exactly as the board requires (PyPI JSON
metadata; sdist `zarr-3.4.2.tar.gz`; published sha256
`645d64f292f457120fc0ca18dbe38f665b4c21aaea38a2a88b5eead8f06f3d28`;
computed sha256 identical; match exact) before any processing. Zarr
is pure Python, so the conversion covers the whole package: the field
layer (`zarr/_field.py`) stands in it, arrays/groups/memory stores
register resident by weak reference, and all four grep-verified
use-time elapsed sites read the fine field clock at φ⁻¹².

## Fixes named by the judging, and applied

1. The CacheStore freshness default must keep upstream's outcome in
   field form — a missing insert stamp reads not-fresh directly,
   rather than subtracting a field-clock value from a true-zero
   default that does not exist. Applied in `cache_store.py` and
   stated in RECORD.md.
2. The four host-seconds CacheStore expiry failures must be named at
   full strength — all four test names, the sleep mechanism, and the
   reason (freshness judged on the run's own clock) — in RECORD.md,
   REVIEW.md, the README and BOARD.md, in the Click named-failure
   form, never smoothed into "identical". Applied.
3. Remaining `time.` sites must be classified, not left silent:
   ZipInfo `date_time` as guest archive data, LocalStore/testing
   sleeps as guest-contract enforcement pacing standing unconverted
   under its own name. Applied in RECORD.md.
4. Foundation slot F16 must record landed only by reference to a
   landed conversion — it now does, to this grade; no separate
   foundation work claimed. Applied.
5. Staging must be verified, not asserted: `converted/` listed after
   landing (104 files, 0 `__pycache__`) and `diff -r` identical to
   the battery-tested tree, with the staged tree itself re-run
   (battery 8/0; suite spot 81 passed / the same 4 named failures).
   Applied.

## Re-grade

**Re-grade: RUN, settled at its label.** Battery numbers: named
suite subset per-file — upstream 2,348 passed / 0 failed / 172
skipped; converted 2,344 passed / 4 failed (the four named
host-seconds CacheStore expiry tests, and no other difference) /
172 skipped. Documented-surface battery: upstream 7 PASS / 1 FAIL
(field_module absent by design); converted 8 PASS / 0 FAIL. Capture
byte-identical on both builds (sha256
`41c1537144fa08ea9aa5521819059c5c5f5e4ef3239a0dc218a0b3dcad17d581`).
Standing limits, at their labels: external dependencies graded as
they stand, never claimed converted; LocalStore retry pacing
unconverted as guest-contract enforcement; guest-data timestamps
unchanged. Foundation slot F16 records as landed by reference.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
