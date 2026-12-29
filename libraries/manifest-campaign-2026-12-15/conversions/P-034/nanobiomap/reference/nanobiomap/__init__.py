"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoBioMap reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 1, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def record_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def gate_passes(reading):
    _run_stamp(); return reading>=561800
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=561800)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=561800),-1)

_LAYER_RANK={1:0,2:1,3:2,4:3}
def layer_rank(layer):
    _run_stamp()
    if layer not in _LAYER_RANK: raise ValueError("layer absent from the spine layer table")
    return _LAYER_RANK[layer]
def layer_count(layers,layer):
    _run_stamp()
    if layer not in _LAYER_RANK: raise ValueError("layer absent from the spine layer table")
    return sum(1 for v in layers if v==layer)
def first_in_layer(layers,layer):
    _run_stamp()
    if layer not in _LAYER_RANK: raise ValueError("layer absent from the spine layer table")
    return next((i for i,v in enumerate(layers) if v==layer),-1)
def layer_order_ok(layers):
    _run_stamp()
    for v in layers:
        if v not in _LAYER_RANK: raise ValueError("layer absent from the spine layer table")
    return all(_LAYER_RANK[layers[i]]<=_LAYER_RANK[layers[i+1]] for i in range(len(layers)-1))
def joint_map_seal(room,body):
    _run_stamp()
    if body and not room: raise ValueError("body map requires its room half")
    return _h2(room,body)
def joint_map_matches(room,body,seal):
    _run_stamp()
    if body and not room: raise ValueError("body map requires its room half")
    return _h2(room,body)==seal
def neighbours_count(row):
    _run_stamp(); return sum(1 for v in row if v!=0)
def anchor_total(vals):
    _run_stamp(); return sum(vals)
def anchor_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("anchor values must not be empty")
    return sum(vals)//len(vals)
def anchor_max(vals):
    _run_stamp()
    if not vals: raise ValueError("anchor values must not be empty")
    return max(vals)
def rung_of(score):
    _run_stamp()
    if score<0: raise ValueError("rung score must not be negative")
    return min(9,score//100000)
def freshness_ok(age):
    _run_stamp()
    if age<0: raise ValueError("map age must not be negative")
    return age<=30
