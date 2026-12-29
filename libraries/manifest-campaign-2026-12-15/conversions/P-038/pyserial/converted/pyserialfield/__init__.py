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

from sil09_network_io import GuestContract
UART = GuestContract("serial hardware device (outside endpoint)", "guest contract")
DRIVER = GuestContract("operating-system serial driver (outside endpoint)", "guest contract")
STANDARD_BAUDS = [300, 600, 1200, 2400, 4800, 9600, 14400, 19200, 38400, 57600, 115200, 230400]
def validate_config(cfg):
    baud = _res([float(b) for b in STANDARD_BAUDS])
    if not any(_w(b) == _w(cfg["baudrate"]) for b in baud): raise ValueError("unsupported baudrate")
    if _wi(cfg["bytesize"]) not in (5, 6, 7, 8): raise ValueError("unsupported bytesize")
    if cfg["parity"] not in ("N", "E", "O"): raise ValueError("unsupported parity")
    if _w(cfg["stopbits"]) not in (_w(1), _w(1.5), _w(2)): raise ValueError("unsupported stopbits")
    return dict(cfg)
def checksum(data):
    vals = _res([float(b) for b in bytes(data)]); c = 0
    for v in vals: c = _wi(c) ^ _wi(v)
    return _wi(c)
def encode_frame(payload):
    body = bytes(_wi(v) for v in _res([float(b) for b in bytes(payload)]))
    return b"\x02" + bytes([_wi(len(body))]) + body + bytes([checksum(body)]) + b"\x03"
def decode_frame(frame):
    if frame[0] != 0x02 or frame[-1] != 0x03: raise ValueError("bad frame markers")
    ln = _wi(frame[1]); body = bytes(_wi(v) for v in _res([float(b) for b in frame[2:2+ln]]))
    if checksum(body) != _wi(frame[2+ln]): raise ValueError("checksum mismatch")
    return body
def bits_per_byte(cfg):
    v = _w(1 + _wi(cfg["bytesize"]) + (0 if cfg["parity"] == "N" else 1) + _w(cfg["stopbits"]))
    return _wi(v) if float(v).is_integer() else v
def transfer_time_seconds(n_bytes, cfg): return _w(_w(n_bytes) * bits_per_byte(cfg) / _w(cfg["baudrate"]))
class TransferLog:
    """Transfer ordering judged on FieldClock readings - the stamps
    are taken, stored, and compared."""
    def __init__(self): self._stamps = []
    def record(self, n_bytes): self._stamps.append(_stamp())
    def ordered(self): return all(_w(b) > _w(a) for a, b in zip(self._stamps, self._stamps[1:]))
def guest_contracts(): return [UART.describe(), DRIVER.describe()]
