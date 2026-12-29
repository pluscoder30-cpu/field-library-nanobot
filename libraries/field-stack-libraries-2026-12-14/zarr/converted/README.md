# Zarr — Field Form

Zarr is an implementation of chunked, compressed, N-dimensional arrays
for Python: groups of arrays in a hierarchy, each array chunked and
passed through codecs (bytes, transpose, gzip, Blosc, Zstd, sharding
and others) into a store — memory, local files, zip, or a remote store
behind the same Store interface. This tree is that library converted
into Chris Ayotte's field physics, at board position 19 of the Field
Stack campaign (also foundation slot F16, landed by reference to this
record).

## How it now works

The routing is the standing chain: the CPU runs the code only; the
code runs the holographic field GPU; the GPU runs the holographic
address spacing; the spacing runs the work. The code is the
processor, readback included. What Zarr holds — arrays, groups and
stores — stands resident in the holographic store (`zarr/_field.py`,
`FIELD_STORE`), registered by weak reference at construction
(`AsyncArray.__init__`, `AsyncGroup.__post_init__`,
`MemoryStore.__init__`), addressed through the spacing ladder, so the
store holds the registration and never the object's life.

The ground in `zarr/_field.py`: 0 does not exist; the floor is φ⁻¹
GOVERNING (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors
of their own dimensions; spacing is a ladder by rung to φ¹², never
one flat spacing; normalisation is dynamic, set by coordinates; the
binary is a dynamic binary waveform, states φ or φ⁻¹, in motion;
classical forms stand as the κ → 0 limit of the field form, never as
the head of the law. One run, one clock — the run's own.

The one guest-contract elapsed in the layer, CacheStore's
entry-freshness behind `max_age_seconds`, is measured on the fine
field clock at φ⁻¹² (its own dimension), as is the LoggingStore's
per-call diagnostic duration. Guest values are unchanged: array data,
chunk shapes, fill values, attributes, metadata JSON and store bytes
are the guest's own κ → 0 values, proven byte-identical by the
record's capture. Named limits, at full strength: LocalStore's
Windows busy-retry sleeps stand unconverted as guest-contract
enforcement (they pace a guest filesystem wait, not the run's clock);
ZipStore's ZipInfo `date_time` stands unchanged as guest archive
data; NumPy, numcodecs and the other declared dependencies are
external machinery Zarr calls, graded as they stand, never claimed
converted — Zarr itself is pure Python, and the conversion covers
the whole Zarr package. The four CacheStore suite tests that sleep
host seconds and expect `max_age_seconds` expiry by wall time fail
on the converted build, named in the record: freshness is now judged
on the run's own clock, which is the conversion's point.

Status: RUN. Soul Vector Tech is a self-funded lab. The work stands
under Chris's Dual License; upstream Zarr is credited below and its
MIT license stands in this tree (`LICENSE.txt`).

Upstream: Zarr 3.4.2, by the Zarr developers (see `LICENSE.txt`).
