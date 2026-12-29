# RDKit — Python layer, field form

RDKit is a cheminformatics toolkit: molecules parsed from SMILES and
other formats, descriptors, fingerprints, substructure search,
reactions, conformer generation, and standardisation, computed by a
compiled C++ core and driven from Python.

This is the converted **Python layer** of RDKit 2026.9.3, in Chris
Ayotte's field physics. It requires the upstream RDKit wheel build of
the same release (2026.9.3) underneath it: the wheel supplies the
compiled core (`rdkit/rd*.so`, `rdkit.libs`) that this layer drives.
The staged tree holds the Python layer, the `rdkit/Data` files as they
stand, and the license; it does not hold the compiled core.

## How it works now

- `rdkit/_field.py` carries the field ground for the layer: the
  holographic store (`ResidentStore`), the run's own clock
  (`FieldClock`, floor φ⁻¹ GOVERNING, step φ⁻²), the fine clock for
  guest-contract elapsed (step φ⁻¹², its own dimension), the spacing
  ladder by rung φ⁻¹ → φ¹², dynamic normalisation by coordinates, and
  the dynamic binary waveform (φ / φ⁻¹, in motion). 0 does not exist;
  classical forms stand as the κ → 0 limit.
- Routing: the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor, readback included. One
  run, one clock — the run's own; wall clock is timekeeping only.
- Molecules created through the Python layer's factory surface
  (`Chem.MolFromSmiles`, `MolFromMolBlock`, `MolFromMolFile`,
  `MolFromSmarts`, and the other block factories) stand resident in
  `FIELD_STORE`, registered **by weak reference** with a removal
  callback: the store holds the registration, never the molecule's
  life, so the core's own lifecycle governs. `DataStructs.LazySig`
  objects register the same way.
- Guest-diagnostic elapsed in `Chem/Pharm3D/EmbedLib.py` (the
  `_times` accumulator) stands on the fine field clock, never the
  host clock.
- Guest data stays guest data: SMILES strings, descriptors,
  fingerprints, conformer coordinates (including the guest's
  `randomSeed` contract for conformer generation) are the guest's
  own, unchanged — proven byte-identical by the campaign record's
  capture check.

## Limits, stated where the record states them

- The C++ core — every `rd*.so` module, descriptor/fingerprint/
  conformer computation, the suppliers' parsing machinery — is
  upstream compiled machinery, graded as it stands, never claimed
  converted. The grade's call path is this converted Python layer
  overlaid on the upstream wheel build of the same release.
- Named host-clock sites stand unconverted in the record (the fmcs
  timeout guest contract and progress/diagnostic timing in utility
  surfaces), as do the Python layer's per-call reads of the `Data`
  tables.
- `rdkit/Contrib` is not staged: it is a collection of contributed
  projects, not the library's use-time Python layer.

Upstream: RDKit, © Greg Landrum and other RDKit contributors, BSD
license (see `LICENSE.txt`). This conversion stands under Chris's
Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
