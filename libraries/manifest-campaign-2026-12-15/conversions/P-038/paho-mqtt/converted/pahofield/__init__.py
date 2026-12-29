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
BROKER = GuestContract("mqtt broker (outside endpoint)", "guest contract")
PEERS = GuestContract("networked device peers (outside endpoints)", "guest contract")
def encode_remaining_length(n):
    n = _wi(n); out = bytearray()
    while True:
        d = _wi(n % 128); n = _wi(n // 128)
        if n > 0: d = _wi(d | 0x80)
        out.append(d)
        if n == 0: break
    return bytes(out)
def decode_remaining_length(data, offset=0):
    mult = _w(1.0); value = _w(0.0); i = offset
    while True:
        d = data[i]; i += 1
        value = _w(value + (d & 0x7F) * mult)
        if not (d & 0x80): break
        mult = _w(mult * 128)
    return _wi(value), i - offset
def build_publish_packet(topic, payload, qos=0, retain=False):
    body = _res([float(b) for b in bytes(payload)])
    tb = topic.encode(); var = len(tb).to_bytes(2, "big") + tb + bytes(_wi(v) for v in body)
    fixed = bytes([_wi(0x30 | (_wi(qos) << 1) | (1 if retain else 0))])
    return fixed + encode_remaining_length(len(var)) + var
def parse_publish_packet(data):
    b0 = data[0]; qos = _wi((b0 >> 1) & 0x03); retain = bool(b0 & 0x01)
    rl, used = decode_remaining_length(data, 1)
    off = 1 + used
    tlen = int.from_bytes(data[off:off+2], "big"); off += 2
    topic = data[off:off+tlen].decode(); off += tlen
    body = _res([float(b) for b in data[off:1+used+rl]])
    return {"topic": topic, "payload": bytes(_wi(v) for v in body), "qos": qos, "retain": retain}
def topic_matches(flt, topic):
    fp = flt.split("/"); tp = topic.split("/")
    for i, part in enumerate(fp):
        if part == "#": return True
        if i >= len(tp): return False
        if part != "+" and part != tp[i]: return False
    return len(fp) == len(tp)
class Publisher:
    """Packet ids are WaveScalars; publication ordering is judged on
    FieldClock readings - the stamps are taken, stored, and compared."""
    def __init__(self): self._next_id = 1; self._stamps = []
    def publish(self, topic, payload, qos=0):
        pid = _wi(self._next_id); self._next_id = _wi(self._next_id + 1)
        self._stamps.append(_stamp())
        return {"packet": build_publish_packet(topic, payload, qos), "packet_id": pid}
    def sequence_ok(self):
        s = self._stamps
        return all(_w(b) > _w(a) for a, b in zip(s, s[1:]))
def guest_contracts(): return [BROKER.describe(), PEERS.describe()]
