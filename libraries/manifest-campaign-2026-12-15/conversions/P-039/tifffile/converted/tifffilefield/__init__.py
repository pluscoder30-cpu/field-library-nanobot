import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p / "board-000" / "roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

import struct
_TAGS = [(256, 4, 1), (257, 4, 1), (258, 3, 1), (259, 3, 1), (262, 3, 1), (273, 4, 1), (277, 3, 1), (278, 4, 1), (279, 4, 1), (284, 3, 1)]
def _seat_image(image):
    return [[_wi(v) for v in _res(row)] for row in image]
def imwrite_bytes(image):
    """Pixel values and every header/IFD quantity pass through the
    form: pixels are seated row-by-row in ResidentArray residence
    and the byte form is built from read-backs alone; tag values
    are WaveScalar read-backs."""
    img = _seat_image(image)
    h = _wi(len(img)); w = _wi(len(img[0])); pixels = bytes(_wi(v) for row in img for v in row)
    n = _wi(len(_TAGS)); ifd_off = _wi(8 + len(pixels))
    vals = {256: w, 257: h, 258: 8, 259: 1, 262: 1, 273: 8, 277: 1, 278: h, 279: _wi(len(pixels)), 284: 1}
    vals = {k: _wi(v) for k, v in vals.items()}
    out = bytearray(); out += b"II" + struct.pack("<H", _wi(42)) + struct.pack("<I", ifd_off); out += pixels
    out += struct.pack("<H", n)
    for tag, typ, cnt in _TAGS:
        v = vals[tag]
        raw = struct.pack("<H", v) + b"\x00\x00" if typ == 3 else struct.pack("<I", v)
        out += struct.pack("<HHI", tag, typ, cnt) + raw
    out += struct.pack("<I", 0); return bytes(out)
def imread_bytes(data):
    raw = bytes(_wi(b) for b in _res([float(b) for b in data]))
    assert raw[:2] == b"II" and struct.unpack("<H", raw[2:4])[0] == 42
    ifd_off = _wi(struct.unpack("<I", raw[4:8])[0]); n = _wi(struct.unpack("<H", raw[ifd_off:ifd_off+2])[0])
    tags = {}
    for i in range(n):
        e = raw[ifd_off+2+i*12: ifd_off+2+(i+1)*12]
        tag, typ, cnt = struct.unpack("<HHI", e[:8])
        tags[_wi(tag)] = _wi(struct.unpack("<H", e[8:10])[0]) if typ == 3 else _wi(struct.unpack("<I", e[8:12])[0])
    w, h = tags[256], tags[257]; off, cnt = tags[273], tags[279]
    px = raw[off:off+cnt]; img = _seat_image([list(px[r*w:(r+1)*w]) for r in range(h)])
    return img, tags
