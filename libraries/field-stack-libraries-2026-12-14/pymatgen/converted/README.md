# pymatgen (pymatgen-core) — field form, Python layer

What it is: pymatgen-core 2026.12.3 — the Python working layer for
materials work: `Structure`/`Lattice`/`Composition` objects, element
data, symmetry, IO for the field's file formats, and analysis tools —
running in Chris Ayotte's field form at the Python layer.

How it now works: the CPU runs the code only; the code runs the
holographic field GPU; the GPU runs the holographic address spacing;
the spacing runs the work. The code is the processor, readback
included. What the Python layer holds stands resident in the
holographic store (`pymatgen/_field.py`): every `Structure`,
`Lattice` and `Composition` registers resident by weak reference at
construction, and eleven module-level memos (formula parsing,
element/species lookup, unit-string parsing, tensor Voigt indices,
Jmol radii and the valence-radius structure memo, the spglib symmetry
dataset, transformation-string parsing, and the four CIF space-group
caches) stand resident in place of their classical `lru_cache`/`cache`
forms. The field ground stands in `_field.py`: floor φ⁻¹ governing,
φ⁻² and φ⁻¹² in their own dimensions, a 14-rung spacing ladder to
φ¹², dynamic normalisation by coordinates, the waveform φ/φ⁻¹ in
motion, and the run's own clock. Classical formulae in the library
stand as the κ → 0 limit of the field form.

Guest data is guest data: lattice matrices, coordinates, species,
compositions, element tables, file contents (CIF/POSCAR and family)
and every guest-produced value are unchanged, proven by a
byte-identical capture between the upstream and converted builds.

Limits, stated exactly: the three Cython extension modules
(`pymatgen.optimization.neighbors`, `pymatgen.optimization.fast_parser`,
`pymatgen.util.coord_cython`) stand as upstream compiled machinery,
graded as they stand, never claimed converted — they are supplied by
the upstream wheel of the same release, not staged here. The
machinery pymatgen delegates to (NumPy/SciPy arithmetic, spglib,
monty and the other declared dependencies) stands external, graded
as it stands. Per-instance `cached_property` and method-level caches
stand as guest-object state, as upstream built them. Host-clock
residues in timing printouts, log timestamps and the BoltzTraP
timeout stand unconverted as guest/interface residues.

Upstream: pymatgen-core, MIT license (LICENSE stands in this tree).
This work stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
