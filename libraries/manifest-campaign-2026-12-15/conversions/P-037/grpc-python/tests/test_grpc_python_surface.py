
import grpcfield as m
def test_varint_roundtrip():
    for v in (0, 1, 127, 128, 300, 16384):
        d, p = m.decode_varint(m.encode_varint(v)); assert d == v
def test_varint_small():
    assert m.encode_varint(1) == b"\x01"
def test_frame_roundtrip():
    payload, rest = m.parse_frame(m.frame_message(b"hello") + b"tail")
    assert payload == b"hello" and rest == b"tail"
def test_string_field():
    data = m.encode_string_field(1, "phi")
    assert m.decode_fields(data) == {1: "phi"}
def test_two_fields():
    data = m.encode_string_field(1, "a") + m.encode_string_field(3, "bc")
    assert m.decode_fields(data) == {1: "a", 3: "bc"}
def test_channel_call_framed():
    payload, rest = m.parse_frame(m.channel_call("Get", b"x")); assert payload == b"Get:x"
def test_empty_payload_frame():
    payload, rest = m.parse_frame(m.frame_message(b"")); assert payload == b""
def test_decode_varint_offset():
    d, p = m.decode_varint(b"\x00" + m.encode_varint(5), 1); assert d == 5
