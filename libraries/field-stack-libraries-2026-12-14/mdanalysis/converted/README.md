# MDAnalysis — field form (Python layer)

MDAnalysis is a Python library for working with molecular dynamics
trajectories: a `Universe` over topology and trajectory data,
`AtomGroup` selections, analysis classes, and readers/writers for
trajectory and topology file formats. This tree is that library's
Python layer in Chris Ayotte's field form, at foundation slot F9.

## How it now works

The routing is the standing chain: the CPU runs the code only; the
code runs the holographic field GPU; the GPU runs the holographic
address spacing; the spacing runs the work. The code is the processor,
readback and writing-down included.

- `MDAnalysis/_field.py` holds the field layer: the governing floor
  φ⁻¹ (0 does not exist; φ⁻² and φ⁻¹² stand in their own dimensions),
  the 14-rung spacing ladder φ⁻¹ → φ¹², dynamic normalisation set by
  coordinates, the φ/φ⁻¹ dynamic binary waveform, and the run's own
  FieldClock (with the fine clock at φ⁻¹² standing for guest-contract
  elapsed in its own dimension). One run, one clock; wall clock is
  timekeeping only.
- Every `Universe` (registered in `MDAnalysis/core/universe.py` at
  the end of construction) and every group built on `GroupBase` —
  AtomGroup, ResidueGroup, SegmentGroup (registered in
  `MDAnalysis/core/groups.py` at construction) — stands resident in
  the holographic store (`FIELD_STORE`, a ResidentStore addressed
  through the spacing ladder), registered **by weak reference**: the
  store holds the registration, never a guest object's life, leaving
  MDAnalysis's own Universe/AtomGroup lifecycle to govern as upstream
  built it.
- Guest data stays guest data: trajectory frame times, coordinates,
  topology attribute values and unit-conversion values are the
  guest's own data and are never replaced by field-clock values.
- On-disk trajectory and topology files are guest-visible κ → 0
  persistence: the file formats stand unchanged as guest artifacts
  (the converted build's written PDB readback is byte-identical to
  upstream's); what the Python layer holds stands resident. The
  classical MDAnalysis surface stands as the κ → 0 limit of the
  field form, never as the head of the law.

## Standing limit, stated where the record states it

The compiled Cython/C extensions — libmdanalysis, the format readers
and writers (`libdcd`, `libmdaxdr`, the XDR/DCD/TRR machinery), the
distance kernels (`c_distances`, `qcprot`, `nsgrid`, `_augment`,
`_cutil`), and encore's compiled pieces — are upstream compiled
machinery. They stand as they stand, graded as they stand, and are
**never claimed converted**. This tree therefore contains the
converted Python layer only; it runs overlaid on the upstream wheel
build of the same release (2.11.0), which supplies the compiled
modules. That overlay is the call path of the grade in the campaign
record.

Upstream: MDAnalysis, LGPLv3+ (LICENSE stands in this tree). This
work stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
