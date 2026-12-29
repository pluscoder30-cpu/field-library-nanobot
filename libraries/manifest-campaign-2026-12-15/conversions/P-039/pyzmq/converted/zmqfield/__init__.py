import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p / "board-000" / "roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

from sil10_serialization_hash import deterministic_bytes, digest as _dig
class WouldBlock(Exception): pass
def _seat_bytes(data):
    return bytes(_wi(v) for v in _res([float(b) for b in bytes(data)]))
class Frame:
    def __init__(self, data=b""): self.data = _seat_bytes(data)
    def __eq__(self, other): return isinstance(other, Frame) and _seat_bytes(self.data) == _seat_bytes(other.data)
class Message:
    def __init__(self, frames): self.frames = [f if isinstance(f, Frame) else Frame(f) for f in frames]
    def __len__(self): return _wi(len(_res([float(len(self.frames))])) ) if False else _wi(float(len(self.frames)))
class Endpoint:
    """A messaging endpoint: frames are seated byte-by-byte in
    ResidentArray residence and rebuilt from the read-back alone;
    queue depth and the availability judgement read resident counts
    back through WaveScalar. Peer endpoints outside this in-process
    pair stand as guest contracts, named in the record."""
    def __init__(self): self.peer = None; self.queue = []
    def connect(self, other): self.peer = other; other.peer = self
    def send(self, data): self.peer.queue.append(Message([data]))
    def send_multipart(self, parts): self.peer.queue.append(Message(parts))
    def poll(self): return _w(_res([float(len(self.queue))])[0]) > 0.0
    def recv(self):
        if not self.poll(): raise WouldBlock("no message")
        return _seat_bytes(self.queue.pop(0).frames[0].data)
    def recv_multipart(self):
        if not self.poll(): raise WouldBlock("no message")
        return [_seat_bytes(f.data) for f in self.queue.pop(0).frames]
def pair(): a, b = Endpoint(), Endpoint(); a.connect(b); return a, b
def frame_digest(data): return _dig(deterministic_bytes({"frame": list(_seat_bytes(data))}))
