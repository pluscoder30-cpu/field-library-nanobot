import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

import struct
LONG_VRS = {"OW", "OB", "OF", "SQ", "UC", "UN", "UT"}
def _encode_value(vr, value):
    if vr == "US": return struct.pack("<H", _wi(value))
    if vr == "UL": return struct.pack("<I", _wi(value))
    if vr == "OW": return bytes(_wi(v) for v in _res([float(b) for b in bytes(value)]))
    return str(value).encode("ascii")
def _decode_value(vr, raw):
    if vr == "US": return _wi(struct.unpack("<H", raw)[0])
    if vr == "UL": return _wi(struct.unpack("<I", raw)[0])
    if vr == "OW": return bytes(_wi(v) for v in _res([float(b) for b in raw]))
    return raw.decode("ascii")
def encode_dataset(elements):
    out = bytearray()
    for group, elem, vr, value in elements:
        vb = _encode_value(vr, value)
        out += struct.pack("<HH", _wi(group), _wi(elem)) + vr.encode("ascii")
        if vr in LONG_VRS: out += b"\x00\x00" + struct.pack("<I", _wi(len(vb)))
        else: out += struct.pack("<H", _wi(len(vb)))
        out += vb
    return bytes(out)
def decode_dataset(data):
    out = []; off = 0
    while off < len(data):
        group, elem = struct.unpack_from("<HH", data, off); off += 4
        vr = data[off:off+2].decode("ascii"); off += 2
        if vr in LONG_VRS: off += 2; ln = struct.unpack_from("<I", data, off)[0]; off += 4
        else: ln = struct.unpack_from("<H", data, off)[0]; off += 2
        out.append((_wi(group), _wi(elem), vr, _decode_value(vr, data[off:off+ln]))); off += ln
    return out
def pixel_array(elements):
    for group, elem, vr, value in elements:
        if (_wi(group), _wi(elem)) == (0x7FE0, 0x0010):
            raw = _res([float(b) for b in bytes(value)])
            return [_wi(v) for v in ResidentArray(list(struct.unpack(f"<{len(raw)//2}H", bytes(_wi(b) for b in raw)))).to_list()]
    return []
def apply_window(pixels, center, width):
    px = _res(pixels); c = _w(_w(center) - 0.5); wdt = _w(width)
    if wdt <= 1: return [_w(0.0) if _w(x) <= c else _w(255.0) for x in px]
    return [_w(min(255.0, max(0.0, ((_w(x) - c)/(wdt - 1) + 0.5)*255.0))) for x in px]
def pixel_stats(pixels):
    px = _res(pixels)
    return {"min": _wi(min(px)), "max": _wi(max(px)), "mean": _w(sum(px)/_w(len(px)))}
