"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

def encode_varint(value):
    out = bytearray(); v = value
    while True:
        b = v & 0x7F; v >>= 7
        if v: out.append(b | 0x80)
        else: out.append(b); break
    return bytes(out)
def decode_varint(data, pos=0):
    shift = 0; result = 0
    while True:
        b = data[pos]; pos += 1; result |= (b & 0x7F) << shift
        if not (b & 0x80): break
        shift += 7
    return result, pos
def frame_message(payload):
    return encode_varint(len(payload)) + payload
def parse_frame(data):
    n, pos = decode_varint(data, 0); return data[pos:pos+n], data[pos+n:]
def encode_string_field(field_no, text):
    raw = text.encode("utf-8"); return encode_varint((field_no << 3) | 2) + encode_varint(len(raw)) + raw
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
    # local guest-contract stub: the remote endpoint stands outside as a guest contract;
    # this is the serialisation leg only, at its label.
    return frame_message(method.encode("utf-8") + b":" + payload)
