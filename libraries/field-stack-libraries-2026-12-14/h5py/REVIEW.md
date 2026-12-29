# REVIEW — h5py (board position 18; also foundation slot F17, by reference)

Review pass over the build, findings named.

1. **Honest reach is the central finding, as with PyArrow and
   ZeroMQ.** Everything a guest experiences as HDF5 — the format,
   the registry, the chunk caches, the reads and writes — executes
   in libhdf5 and the Cython layer. The conversion converts the
   Python layer and the record says so at full strength, at the
   binding-layer label. No finding against the build; a finding
   against any larger claim, which the record does not make.
2. **The identifier registry has exactly the weakref character the
   brief predicted — verified in source, not assumed.**
   `_objects.templ.pyx` line 121: `registry =
   weakref.WeakValueDictionary()`, guarded by `phil`, with nonlocal
   invalidation setting `obj.id = 0`. That registry is Cython —
   upstream machinery, named, not converted. The Python-layer store
   therefore registers by weak reference too, so the two registries
   agree in character and neither fights the object's own lifecycle.
   Verified live before building: `weakref.ref` succeeds on both
   File and Dataset.
3. **The clock hiding place is genuinely empty in the Python
   layer.** A full grep of the use-time `.py` modules finds no host
   clock import or elapsed enforcement (the only `import time` in
   the sdist is in `tests/`). The record names the empty place and
   claims no removal — per the standing lesson. The fine clock
   stands in `_field.py` unexercised by any guest contract in this
   layer, and the record says exactly that.
4. **Registration point is single and central.** One edit site —
   `HLObject.__init__` in `_hl/base.py` — covers File, Group,
   Dataset and Datatype, because all four stand on HLObject. No
   per-class wrappers, no factory signatures re-signed (the PyArrow
   wrapper risk does not arise here). The battery's field check
   proves registration happens on file open + dataset creation and
   the store grows; the suite subset (162 tests, incl. the
   group-heavy test_group at 122) passes identically.
5. **Registration under `phil` checked.** `HLObject.__init__` is
   `@with_phil`-decorated upstream; `register_resident` takes no
   h5py lock and touches only the field store and the field clock,
   so no lock-ordering hazard is introduced. Suite + battery green
   on the converted build is the run's evidence.
6. **Per-object caches named, not dressed as conversions.**
   `Dataset._cache_props` and `_hl/base.py`'s local `cached_property`
   remain as upstream built them, inside objects that now stand
   resident. RECORD.md states this plainly rather than claiming a
   cache strip that did not happen in the Python layer, and
   libhdf5's `rdcc_*` chunk caches are named as compiled-core
   machinery.
7. **Capture identity is stronger than usual here, and is reported
   exactly as measured.** The written HDF5 file's sha256 is
   identical on both builds
   (`20b28d7c4737343e410ac273b637fdd9ede0d6488f8ec0e1de48ebca5864387a`).
   That is the κ → 0 persistence row in the comparison: agreement
   by design, not a conversion claim.
8. **Desk handling named.** All scratch, venvs and TMPDIR in
   `/var/tmp` (the 512 MB `/tmp` tmpfs stands at 99%); suite run
   per-file throughout; proxy env stripped for suite/battery runs.
   No failed run contributed any number to the record. One battery
   defect during diagnosis (a malformed assert in the battery
   itself, and a JSON serialisation slip in the capture script) was
   fixed in the battery, not in the library, and both builds were
   re-run after the fix — the upstream standard stands at 7 PASS
   from the corrected battery.
9. **Converted tree contents checked.** 20 files, use-time only;
   the absence of the compiled core, Cython sources and tests is
   deliberate and documented. The staged `h5py/` package is the
   battery-tested build-conv tree (copied after the final runs; no
   code changed after those runs).

No other findings. The build stands for judging.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
