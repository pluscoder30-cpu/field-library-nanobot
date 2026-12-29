# REVIEW — ASE, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **The brief's "small compiled helper surface" does not exist in
   the source (source wins).** Grep/find over the digest-verified
   sdist: 0 compiled sources (`*.c`, `*.cpp`, `*.f`, `*.f90`,
   `*.pyx`, `*.so`); the wheel is `py3-none-any`. No binding-layer
   label applies to this library. Named at the head of RECORD.md
   rather than the brief's description being repeated.
2. **First battery run failed 4 of 12 checks — all four were
   battery-side errors, not upstream behaviour.** (a) ASE 3.30's
   `VelocityVerlet` takes `timestep=`, not `dt=`; (b) the default
   Lennard-Jones (σ=1) at 3.8 Å sits at its zero crossing — the
   check now uses 1.12 Å (energy −0.994344671183, in the capture);
   (c) `units._e` is the CODATA-2014 value 1.6021766208e-19 the
   module itself declares in use, not the 2018 SI value the check
   first asserted — the check now asserts upstream's own shipped
   value, which is the guest-data point of the check; (d)
   `NeighborList.get_neighbors` returns a 2-tuple in this release —
   the check now uses `neighbor_list('ijd', …, 3.0)` and the fcc
   first-shell count 8 × 12. After the fixes, upstream battery
   11 PASS / 0 FAIL / 1 SKIP and the capture completed; the same
   fixed battery is the one the converted build was held against.
3. **`wannier.py` patch needed its import added by hand.** The
   strip replaced `@functools.lru_cache(maxsize=10000)` with
   `@_field.resident_cached(maxsize=10000)`; the module imported
   only `functools`, so `from ase import _field` was added beside
   it. Caught by reading the module's import block after patching,
   before any run; the converted build imports and the subset runs
   clean. `functools` remains imported (now unused) — harmless, left
   as upstream wrote it.
4. **Weak-reference lifecycle verified live, not assumed.** On the
   converted build: `FIELD_STORE` 0 → 1 on `Atoms('H2', …)`
   construction, back to 0 after the object is deleted and
   collected. Calculators register through both bases
   (`BaseCalculator.__init__` and the legacy `Calculator.__init__`
   results sites) — the EMT/LJ battery checks and the suite's
   `test_calculator` exercise both paths.
5. **Clock place checked at its full extent, not sampled.** The
   diagnosis grep covered every non-test module for `time.time`,
   `monotonic`, `perf_counter`, `time.sleep`, `datetime.now`. The
   core (atoms, calculator bases, md, optimizer bases) is clean of
   host-clock readings; every hit found is named in RECORD.md
   hiding place 3 at its site (precon printouts, oldqn, dimer,
   wannier, loggingcalc's guest walltime list, exciting runner,
   io file-header stamps, openmx/vasp/bundletrajectory polling
   sleeps). None is a run clock; none is claimed removed.
6. **Memo sweep covered the whole package, subpackages included**
   (the Rich addendum lesson). The grep ran over all of `ase/`
   recursively, not top-level modules only: exactly four
   module-level classical caches exist (formula, spacegroup,
   dependencies, wannier) and all four stand converted.
   `cached_property` sites were enumerated separately and classified
   as per-instance guest-object state in the record — not silently
   passed over, not claimed converted.
7. **Interface intact.** No public name removed or re-signed:
   `Atoms`, `Calculator`, the four memoised functions keep their
   call forms through `resident_cached` (including
   `maxsize=10000`); `ase_version_info()` returns `ase-3.30.0` on
   the converted build; capture byte-identical to upstream.
8. **Desk failure form, as it actually stood.** Tar's ownership
   step failed on first extraction (`Operation not permitted` on
   chown only); content writes, venv installs and staging copies
   all stood. Re-extraction used `--no-same-owner`. Recorded in
   RECORD.md at its exact scope — not generalised into a session
   write failure that did not happen.
9. **Staging verified as it landed.** Converted tree staged early
   (before the records were written) and `diff -r` against the
   build tree: identical. Final count and cache check in JUDGE.md.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
