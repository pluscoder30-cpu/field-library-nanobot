# REVIEW — PyVista, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery expectations corrected against the source, not the
   brief's guesses (diagnosis-stage catches).** The first battery run
   failed `creation` and `composite` on numbers taken from assumption:
   `pv.Cube()` stands at 8 points / 6 cells (not 24/6) and
   `MultiBlock.combine()` at 850 points for sphere+cube; the capture
   script's `mesh.cells` does not exist on `PolyData` in 0.49.3
   (`faces` is the surface). All three were read off the upstream
   build directly and the battery/capture corrected before any
   converted run — the upstream standard is 10 core PASS, and no
   converted number was ever compared against an assumed one.
2. **The shipped suite is a repo suite (review of the standard).**
   The sdist's 11 test files were run per-file before the battery was
   trusted: 7 fail collection on the absent repo `tests` package,
   `test_hooks.py` errors on absent repo files, `test_gc_check.py`
   needs the harness and `refleak`. The three runnable files were run
   on both builds and agree per file, including `test_meshio.py`'s
   failure set (3 failed / 2 errors), every item traced to the absent
   conftest fixtures (`hexbeam`, `sphere`) in the failure output —
   harness absence, not library behaviour, on both builds alike. The
   grade's reliance on the documented-surface battery is named in
   RECORD.md as the weaker standard, not smoothed.
3. **Weak-reference holding verified live, not assumed.** The
   `field_module` battery check stores a weakref-able object in
   `FIELD_STORE`, deletes it, and asserts the store did not keep it
   alive; the compare run shows the store's registrations stepping
   with real calls (`has_module` → store length 1; a dataset locator
   access → 31). Non-weakref-able memo values (tuples from
   `_hex_to_channels`, strings from `_load_css`, bools from
   `has_module`) fall to address entries by design — the NetworkX
   form — and the battery's cache-machinery check exercises all three
   kinds on the converted build.
4. **No classical cache form remains in the converted layer.** Grep
   over `converted/pyvista/` after the edits: no `functools.cache`,
   `functools.lru_cache` or `functools.cached_property` outside
   `_field.py`'s own docstring; all 15 sites carry `resident_cached`
   / `resident_cached_property`. Grep also confirms no
   `cache_clear`/`cache_info` call site existed upstream, so no guest
   met a changed interface. The diagnosis grep covered the whole
   package tree including subpackages (the Rich `_unicode_data`
   lesson applied: `ext/`, `jupyter/`, `examples/`, `plotting/
   utilities/` sites were all in the first pass).
5. **Circular-import check.** `_field.py` imports only `functools`,
   `math`, `weakref`, `typing`; the nine edited modules import it as
   `pyvista._field`. The converted build imports cleanly in the
   overlay venv (package-first and submodule orders exercised by the
   battery, the capture and the shipped subset runs) with no import
   error.
6. **Guest pacing classified, not converted.** The plotter's
   host-clock sites were read in place before classification:
   movie-step pacing (plotter.py:7280–7300), the 60 FPS interactor
   pacing (8839–8856), the redraw throttle (2990), double-click
   timing (render_window_interactor.py:372), demo pacing
   (demos.py:289–310). All are guest contracts in seconds; per the
   RDKit form they stand in their own denominations, named in
   RECORD.md — none is presented as the run's clock, none was
   re-measured on the field clock.
7. **Interface intact.** No public name removed or re-signed; the
   converted decorators accept the exact call forms upstream used
   (bare, `(None)`-equivalent unbounded, `maxsize=1024`); capture
   byte-identical; `check_depth_peeling`'s cache was converted but
   its GL probe was not run on this desk — named as a limit in
   RECORD.md, not silently included in the graded surface.

## What the review did not find

No remaining classical cache site in the layer; no build tree, cache
or scratch inside `converted/` (verified: 199 files, 0 `__pycache__`
/ `.pyc`); no guest-visible deviation in the battery, the capture, or
the runnable shipped subset; no number in the record taken from a
failed or assumed run.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
