
import pytest, pyserialfield as m
CFG = {"baudrate": 9600, "bytesize": 8, "parity": "N", "stopbits": 1}
def test_config_ok_and_bad():
    assert m.validate_config(CFG)["baudrate"] == 9600
    with pytest.raises(ValueError): m.validate_config({**CFG, "baudrate": 12345})
    with pytest.raises(ValueError): m.validate_config({**CFG, "bytesize": 9})
def test_frame_roundtrip_and_checksum():
    f = m.encode_frame(b"HELLO"); assert m.decode_frame(f) == b"HELLO"
    bad = bytearray(f); bad[3] ^= 0xFF
    with pytest.raises(ValueError): m.decode_frame(bytes(bad))
def test_checksum_value():
    assert m.checksum(b"\x01\x02\x03") == 0
    assert m.checksum(b"AB") == (65 ^ 66)
def test_transfer_time_and_order():
    assert abs(m.transfer_time_seconds(100, CFG) - 100*10/9600) < 1e-12
    log = m.TransferLog(); log.record(10); log.record(20); assert log.ordered()
