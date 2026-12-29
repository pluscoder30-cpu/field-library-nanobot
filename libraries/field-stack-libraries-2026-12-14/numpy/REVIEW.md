# REVIEW — NumPy (numpy) (foundation slot F1)

Review pass over the build, findings named.

1. **Honest reach is the central finding, as with PyArrow and h5py —
   at larger scale.** Everything a guest experiences as NumPy's speed
   and substance — ndarray buffers, ufuncs, LAPACK, pocketfft, the
   bit generators — executes in the compiled C core (20 `.so`
   extensions in the wheel). The conversion converts the Python layer
   and the record says so at full strength, at the binding-layer
   label. No finding against the build; a finding against any larger
   claim, which the record does not make. The brief's own framing is
   confirmed by the source: the array *is* the memory model, and the
   array's buffer machinery is in the core — the record states that
   boundary exactly rather than implying the store replaced it.
2. **The C factories are not wrapped, and that is a deliberate,
   named difference from PyArrow.** PyArrow's wrapped factories sit
   in its Python `__init__`; NumPy's `array`/`zeros`/`arange`/… are
   C functions re-exported by `numpy/__init__.py`. A Python wrapper
   would change their identity — a guest-visible break, not a
   substrate change. Resident registration therefore stands where
   the Python layer itself creates/holds: the einsum memo (the
   layer's one `lru_cache`, both sites) and `memmap` (the layer's
   own array class). RECORD.md names the limit at full strength.
3. **Weak-reference registration was verified live before building,
   per the standing lesson.** On 2.5.5, `weakref.ref` succeeds on
   both a plain ndarray and a memmap (checked in the upstream venv
   before any edit). `register_resident` holds registrations by weak
   reference with a removal callback, descriptor-only for objects
   that refuse weakrefs, and never raises into a guest path. Live
   check on the converted build: FIELD_STORE 0 → 1 on memmap
   creation, back to 0 after release and gc; an optimised einsum
   leaves its 2 parsed-equation entries resident in the store.
4. **The clock hiding place is nearly empty, named at its extent,
   not dressed as a strip.** Full grep of the non-test Python layer:
   no `monotonic`/`perf_counter`, no elapsed enforcement. The two
   host-time sites (`f2py/rules.py` generation stamp;
   `testing/_private/utils.py` load display) are guest/build
   residues, recorded as limits. The fine clock stands in `_field.py`
   unexercised by any guest contract in this layer, and the record
   says exactly that (the PyArrow form).
5. **Guest contracts held byte-identically, proven not asserted.**
   Seeded RNG (`default_rng(42)` sequence, `SeedSequence(12345)`
   state), datetime64 arithmetic, `.npy` bytes (sha256 identical),
   linalg/FFT results — all in the capture, identical on both builds.
   The suite subset includes `test_seed_sequence` and `test_api` for
   the same reason.
6. **The carry was weighed and stands carried.** The brief warned
   the large interdependent Python layer might weigh as not-carrying
   (the spdlog/Gymnasium weighing). In this session the desk-side
   write failure did not stand: campaign-home write test passed,
   staging landed incrementally before the converted runs, and the
   staged tree verified byte-identical to the battery-tested tree
   (0 mismatches over 169 files). Every wheel `.py` was verified
   byte-identical to the digest-verified sdist (406/406, `__config__.py`
   the sole wheel-generated exception). No number in the record comes
   from a failed run: the one failed command in the session was a
   first venv install attempt against a mis-named wheel copy
   ("not a valid wheel filename") before any test ran; it was
   corrected by using the wheel's proper filename (same verified
   bytes, sha256 re-checked) and no result was taken from it.
7. **Suite scope is a subset, named.** 7 files, 245 tests, chosen to
   cover the converted sites and pure-Python centres. NumPy's full
   suite (249 test files) was not run and the record does not imply
   it was. Suite work was per-file throughout, per the desk note;
   proxy env stripped throughout.
8. **Circular-import check.** `_field.py` imports only stdlib
   (`functools`, `math`, `typing`, `weakref`); `numpy/__init__.py`
   imports it during package init and `_core/einsumfunc.py` /
   `_core/memmap.py` import from it during `_core` init. Full import
   and the whole subset/battery ran without import errors on the
   converted build, in both import orders exercised by the runs
   (package-first via pytest --pyargs, direct via battery/capture).
9. **Converted tree contents checked.** 171 files, use-time only;
   the absence of the compiled core, `.pyi` stubs, tests,
   `conftest.py` and `random/_examples/` is deliberate and documented
   in RECORD.md, not an omission. The staged `numpy/` package is
   byte-identical to the battery-tested build-conv tree.
10. **Floor discrepancy handled per the ruling.** Teardown doc 01
    states φ⁻²; Chris's 2026-12-14 ruling (φ⁻¹ GOVERNING) governs.
    RECORD.md names the discrepancy at its head, as the PyO3 record
    did; `_field.py` follows the ruling.

No other findings. The build stands for judging.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
