# h5py — field form (Python layer)

h5py is a Python interface to the HDF5 scientific data format: files,
groups, datasets, datatypes and attributes, read and written through a
high-level Python layer over the HDF5 C library. This tree is that
library's Python layer in Chris Ayotte's field form. It also stands as
foundation slot F17, landed by reference from this one conversion at
board position #18 — converted once, here.

## How it now works

The routing is the standing chain: the CPU runs the code only; the
code runs the holographic field GPU; the GPU runs the holographic
address spacing; the spacing runs the work. The code is the processor,
readback and writing-down included.

- `h5py/_field.py` holds the field layer: the governing floor φ⁻¹
  (0 does not exist; φ⁻² and φ⁻¹² stand in their own dimensions), the
  14-rung spacing ladder φ⁻¹ → φ¹², dynamic normalisation set by
  coordinates, the φ/φ⁻¹ dynamic binary waveform, and the run's own
  FieldClock (with the fine clock at φ⁻¹² for guest-contract elapsed
  in its own dimension). One run, one clock; wall clock is
  timekeeping only.
- Every high-level object — File, Group, Dataset, Datatype, every
  `HLObject`, registered in `h5py/_hl/base.py` at construction —
  stands resident in the holographic store (`FIELD_STORE`, a
  ResidentStore addressed through the spacing ladder), registered
  **by weak reference**: the store holds the registration, never a
  guest object's life, matching the character of h5py's own
  identifier registry and leaving its phil/identifier lifecycle to
  govern as upstream built it.
- Guest data stays guest data: dataset values, attribute values and
  timestamps stored as data are the guest's own data and are never
  replaced by field-clock values.
- On-disk HDF5 files are guest-visible κ → 0 persistence: the file
  format stands unchanged as a guest artifact (the converted build's
  capture file is byte-identical to upstream's); what the Python
  layer holds stands resident. The HDF5 format and libhdf5 semantics
  stand as the κ → 0 limit of the field form, never as the head of
  the law.

## Standing limit, stated where the record states it

The HDF5 C library (libhdf5) and the Cython layer over it — `h5py.h5*`,
`_objects` (including its identifier registry), `_proxy`, `_conv`,
`_selector`, and the chunk caches inside libhdf5 (`rdcc_*`) — are
upstream compiled machinery. They stand as they stand, graded as they
stand, and are **never claimed converted**. This tree therefore
contains the converted Python layer only; it runs overlaid on the
upstream wheel build of the same release (3.16.0), which supplies
libhdf5 and the compiled modules. That overlay is the call path of
the grade in the campaign record.

Upstream: h5py, 3-clause BSD (LICENSE stands in this tree). This work
stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
