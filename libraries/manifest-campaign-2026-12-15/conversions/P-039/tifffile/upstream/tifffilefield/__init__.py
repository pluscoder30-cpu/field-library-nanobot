"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import struct
_TAGS = [(256, 4, 1), (257, 4, 1), (258, 3, 1), (259, 3, 1), (262, 3, 1), (273, 4, 1), (277, 3, 1), (278, 4, 1), (279, 4, 1), (284, 3, 1)]
def imwrite_bytes(image):
    h = len(image); w = len(image[0]); pixels = bytes(v for row in image for v in row)
    n = len(_TAGS); ifd_off = 8 + len(pixels)
    vals = {256: w, 257: h, 258: 8, 259: 1, 262: 1, 273: 8, 277: 1, 278: h, 279: len(pixels), 284: 1}
    out = bytearray(); out += b"II" + struct.pack("<H", 42) + struct.pack("<I", ifd_off); out += pixels
    out += struct.pack("<H", n)
    for tag, typ, cnt in _TAGS:
        v = vals[tag]
        raw = struct.pack("<H", v) + b"\x00\x00" if typ == 3 else struct.pack("<I", v)
        out += struct.pack("<HHI", tag, typ, cnt) + raw
    out += struct.pack("<I", 0); return bytes(out)
def imread_bytes(data):
    assert data[:2] == b"II" and struct.unpack("<H", data[2:4])[0] == 42
    ifd_off = struct.unpack("<I", data[4:8])[0]; n = struct.unpack("<H", data[ifd_off:ifd_off+2])[0]
    tags = {}
    for i in range(n):
        e = data[ifd_off+2+i*12: ifd_off+2+(i+1)*12]
        tag, typ, cnt = struct.unpack("<HHI", e[:8])
        tags[tag] = struct.unpack("<H", e[8:10])[0] if typ == 3 else struct.unpack("<I", e[8:12])[0]
    w, h = tags[256], tags[257]; off, cnt = tags[273], tags[279]
    px = data[off:off+cnt]; return [list(px[r*w:(r+1)*w]) for r in range(h)], tags
