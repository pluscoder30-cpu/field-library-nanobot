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

class Context:
    """Topic delivery in field form: message data passes through
    WaveScalar and the delivered value is the read-back; subscriber
    counts and topic counts read resident counts back. Outside
    hardware, drivers and peer nodes stand as guest contracts,
    named in the record."""
    def __init__(self): self.nodes = []; self.subs = {}
    def register(self, node): self.nodes.append(node)
    def subscribe(self, topic, cb): self.subs.setdefault(topic, []).append(cb)
    def publish(self, topic, msg):
        data = _w(msg["data"])
        for cb in self.subs.get(topic, []): cb({"data": data})
    def count_subscribers(self, topic): return _wi(float(len(self.subs.get(topic, []))))
    def topic_names(self): return sorted(self.subs.keys())
class Node:
    def __init__(self, ctx, name): self.ctx = ctx; self.name = name; ctx.register(self); self.received = []
    def create_subscription(self, topic): self.ctx.subscribe(topic, self.received.append)
    def publish(self, topic, value): self.ctx.publish(topic, {"data": _w(value)})
