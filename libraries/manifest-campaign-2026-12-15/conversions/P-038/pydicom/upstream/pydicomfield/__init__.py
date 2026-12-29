"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import struct
LONG_VRS = {"OW", "OB", "OF", "SQ", "UC", "UN", "UT"}
def _encode_value(vr, value):
    if vr == "US": return struct.pack("<H", value)
    if vr == "UL": return struct.pack("<I", value)
    if vr == "OW": return bytes(value)
    return str(value).encode("ascii")
def _decode_value(vr, raw):
    if vr == "US": return struct.unpack("<H", raw)[0]
    if vr == "UL": return struct.unpack("<I", raw)[0]
    if vr == "OW": return bytes(raw)
    return raw.decode("ascii")
def encode_dataset(elements):
    out = bytearray()
    for group, elem, vr, value in elements:
        vb = _encode_value(vr, value)
        out += struct.pack("<HH", group, elem) + vr.encode("ascii")
        if vr in LONG_VRS: out += b"\x00\x00" + struct.pack("<I", len(vb))
        else: out += struct.pack("<H", len(vb))
        out += vb
    return bytes(out)
def decode_dataset(data):
    out = []; off = 0
    while off < len(data):
        group, elem = struct.unpack_from("<HH", data, off); off += 4
        vr = data[off:off+2].decode("ascii"); off += 2
        if vr in LONG_VRS: off += 2; ln = struct.unpack_from("<I", data, off)[0]; off += 4
        else: ln = struct.unpack_from("<H", data, off)[0]; off += 2
        out.append((group, elem, vr, _decode_value(vr, data[off:off+ln]))); off += ln
    return out
def pixel_array(elements):
    for group, elem, vr, value in elements:
        if (group, elem) == (0x7FE0, 0x0010):
            return list(struct.unpack(f"<{len(value)//2}H", bytes(value)))
    return []
def apply_window(pixels, center, width):
    c = center - 0.5
    if width <= 1: return [0.0 if x <= c else 255.0 for x in pixels]
    return [min(255.0, max(0.0, ((x - c)/(width - 1) + 0.5)*255.0)) for x in pixels]
def pixel_stats(pixels):
    return {"min": min(pixels), "max": max(pixels), "mean": sum(pixels)/len(pixels)}
