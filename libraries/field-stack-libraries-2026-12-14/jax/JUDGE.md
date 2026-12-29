# JUDGE — JAX (jax) (foundation slot F13), verdict at the record

Judge pass at the record: RECORD.md, REVIEW.md, the converted tree as
staged, and the battery outputs in scratch
(`~/workspace/jax-scratch-work/`).

## Verdict

**RUN — Python layer only (binding-layer / overlay label)** — settled
at its label, not raised. No part of the verdict is PROVISIONAL on
the converted-NumPy (F1) or converted-SciPy (F2) question: both runs
stood on upstream NumPy 2.5.5 / SciPy 1.18.1, so no graded part
touches that question (RECORD.md head states this exactly, with the
re-grade condition for a future composition over converted
NumPy/SciPy named).

The conversion stands: diagnosis before (JAX 0.12.1, digest-verified
sdist and both wheels, wheel↔sdist Python layer byte-identical at
641/641, five hiding places named with the PRNG-key, compilation-
cache, config-store, profiler and timing classifications made
exactly, and the compute-honesty boundary stated at the head); the
strip carried with a field replacement standing in every removed
silicon's place in the layer's reach (`jax/_field.py`: ResidentStore
by weak reference, FieldClock + fine clock at φ⁻¹², φ⁻¹ governing
floor, 14-rung spacing ladder to φ¹², dynamic normalisation, φ/φ⁻¹
waveform; the cache registry standing resident by weak reference —
108 registrations measured at import; the five named memo sites
standing in `resident_cached`; classical surface re-headed as the
κ → 0 limit); equivalence held (converted battery 11 PASS / 0 FAIL
against the upstream standard of 10 core PASS + field-module
absence; capture byte-identical, sha256 identical; supplementary
smoke identical); the static | motion comparison shown by the
batteries' own numbers, with the agreements (guest-visible
behaviour; compiled-core behaviour; guest data values) reported as
agreements, not bent.

## Fixes the judging named, and their disposition

1. Battery assertion defects (dtype promotion under x64-disabled
   defaults; the smoke's nonexistent `jax.scipy.linalg.norm`) —
   **fixed** in the battery/smoke, upstream standard re-run clean
   before any converted run was graded. (REVIEW.md finding 1.)
2. Grade label must carry its limit in the label itself — RECORD.md
   grade and this verdict both settle at **RUN — Python layer only
   (binding-layer / overlay label)**, with the head-of-record
   statement that XLA and every backend stand unconverted and the
   graded backend was CPU. Applied.
3. Staging — verified clean after landing: **648 files, 0 caches**,
   use-time contents only (`jax/` Python layer incl. `_field.py`,
   `LICENSE`, `README.md`); staged tree byte-identical to the
   battery-tested build tree (`diff -rq`, 0 mismatches).

## Limits that stand with the grade (not smoothed)

- **jaxlib/XLA stands unconverted** — the XLA compiler, every
  backend, the compiled `WeakrefLRUCache` storage behind the ~189
  tracing-cache call sites, the compiled pytree/config extensions.
  Upstream compiled machinery, graded as it stands; the grade's call
  path is the converted Python layer overlaid on the upstream jax
  wheel build of the same release 0.12.1, standing on the verified
  jaxlib wheel. This conversion does not replace XLA or any backend.
- The graded backend was **CPU only** (`CpuDevice(id=0)`); no
  GPU/TPU or multi-device backend was present or graded.
- Equivalence rests on the documented-surface battery (10 core
  checks) plus capture identity and a supplementary smoke — not on
  JAX's shipped suite, which the sdist does not carry (no `tests/`
  tree). A weaker standard, recorded as such.
- The persistent compilation cache (disk `LRUCache`), the config
  store, the remaining plain `functools` cache sites beyond the five
  converted, and the classified host-clock diagnostic sites stand
  unconverted, each named in the record at its classification.
- The field routing and store are stated in code on desk hardware;
  no field GPU was measured in this job. Nothing in the record blends
  measured desk numbers with the field form.

## Re-grade

After fixes 1–3: battery **11 PASS / 0 FAIL**, capture identity
**True** (sha256 identical), resident-store liveness measured (108 →
113), comparison reproduced, staging verified clean.
The verdict settles at **RUN — Python layer only (binding-layer /
overlay label)** at its label.

Driver and call path for this grade: `battery.py`, `capture.py`,
`compare.py`, `smoke.py` in `~/workspace/jax-scratch-work/`, run with
the scratch venvs (proxy env stripped, `PYTHONDONTWRITEBYTECODE=1`)
against the upstream wheel build and against the converted Python
layer overlaid on the upstream jax wheel build standing on the
verified jaxlib wheel (venv-conv), run and read back in this session.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
