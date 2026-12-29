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

def _bytes_res(data):
    return _res([float(b) for b in data])
def _read_bytes(vals):
    return bytes(int(round(v)) for v in vals)
def encode_varint(value):
    v = _wi(value); out = []
    while True:
        b = _wi(v & 0x7F); v = _wi(v >> 7)
        if v: out.append(_wi(b | 0x80))
        else: out.append(b); break
    return _read_bytes(_res(out))
def decode_varint(data, pos=0):
    d = _bytes_res(data); shift = 0; result = 0; p = _wi(pos)
    while True:
        b = _wi(d[p]); p += 1; result = _wi(result | ((b & 0x7F) << shift))
        if not (b & 0x80): break
        shift += 7
    return result, p
def frame_message(payload):
    return encode_varint(len(_bytes_res(payload))) + payload
def parse_frame(data):
    n, pos = decode_varint(data, 0); return data[pos:pos+n], data[pos+n:]
def encode_string_field(field_no, text):
    raw = text.encode("utf-8"); fn = _wi(field_no)
    return encode_varint((fn << 3) | 2) + encode_varint(len(_bytes_res(raw))) + raw
def decode_fields(data):
    out = {}; pos = 0
    while pos < len(data):
        tag, pos = decode_varint(data, pos); field_no = tag >> 3; wt = tag & 7
        if wt == 2:
            ln, pos = decode_varint(data, pos); out[field_no] = data[pos:pos+ln].decode("utf-8"); pos += ln
        elif wt == 0:
            v, pos = decode_varint(data, pos); out[field_no] = v
        else: raise ValueError("unsupported wire type")
    return out
def channel_call(method, payload):
    # The remote endpoint stands outside as a guest contract (SIL-09), named, never claimed
    # converted; this is the serialisation leg (SIL-10) in field form only, at its label.
    return frame_message(method.encode("utf-8") + b":" + payload)
