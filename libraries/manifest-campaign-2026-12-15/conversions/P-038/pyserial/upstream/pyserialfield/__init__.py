"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

STANDARD_BAUDS = [300, 600, 1200, 2400, 4800, 9600, 14400, 19200, 38400, 57600, 115200, 230400]
def validate_config(cfg):
    if cfg["baudrate"] not in STANDARD_BAUDS: raise ValueError("unsupported baudrate")
    if cfg["bytesize"] not in (5, 6, 7, 8): raise ValueError("unsupported bytesize")
    if cfg["parity"] not in ("N", "E", "O"): raise ValueError("unsupported parity")
    if cfg["stopbits"] not in (1, 1.5, 2): raise ValueError("unsupported stopbits")
    return dict(cfg)
def checksum(data):
    c = 0
    for b in data: c ^= b
    return c
def encode_frame(payload):
    body = bytes(payload)
    return b"\x02" + bytes([len(body)]) + body + bytes([checksum(body)]) + b"\x03"
def decode_frame(frame):
    if frame[0] != 0x02 or frame[-1] != 0x03: raise ValueError("bad frame markers")
    ln = frame[1]; body = bytes(frame[2:2+ln])
    if checksum(body) != frame[2+ln]: raise ValueError("checksum mismatch")
    return body
def bits_per_byte(cfg): return 1 + cfg["bytesize"] + (0 if cfg["parity"] == "N" else 1) + cfg["stopbits"]
def transfer_time_seconds(n_bytes, cfg): return n_bytes * bits_per_byte(cfg) / cfg["baudrate"]
class TransferLog:
    def __init__(self): self._marks = []
    def record(self, n_bytes): self._marks.append(len(self._marks) + 1)
    def ordered(self): return all(b > a for a, b in zip(self._marks, self._marks[1:]))
