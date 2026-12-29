import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — phi geometry, motion, no true zero (0 is phi's crossing, floor phi^-2), the dynamic binary waveform (states phi or phi^-1, in motion); the conventional static stack is not a fallback in code or in words.
NanoAPI created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes via SIL-10 road."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
from sil10_serialization_hash import digest as _fdigest, deterministic_bytes as _fbytes
_CLOCK = FieldClock(); _STAMPS=[]; _LAST_STAMPS=[]
def dispatch_stamps(): return list(_STAMPS)
def _stamp():
    s=_CLOCK.stamp(); _STAMPS.append(s); return s
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[_stamp(),_stamp()]; return _LAST_STAMPS
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(WaveScalar(float(x)).classical)
def _res(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _count(vals): return _wi(ResidentArray([1.0 for _ in vals]).sum()) if vals else 0
def _sum(vals): return _wi(ResidentArray([float(v) for v in vals]).sum()) if vals else _wi(0)
def _flag(cond): return _w(2.0 if cond else 1.0)==2.0
def _cmp(a,b):
    if _flag(a>b): return 1
    if _flag(a<b): return -1
    return 0
def _max(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==1): best=_wi(v)
    return best
def _min(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==-1): best=_wi(v)
    return best
def _hash16(text): return _fdigest(str(text).encode())[:16]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0

def _member(item, pool): return _flag(_count([1 for p in pool if _flag(str(p)==str(item))])>0)
def route_exists(route, routes): _run_stamp(); return _member(route, routes)
def route_count(routes): _run_stamp(); return _count(routes)
def _distinct(vals):
    out=[]
    for v in vals:
        if not _member(v, out): out.append(v)
    return out
def on_schema(payload_fields, schema_fields):
    _run_stamp(); dp=_distinct(payload_fields); ds=_distinct(schema_fields); return _flag(_count([f for f in dp if _member(f, ds)])==_count(dp)) and _flag(_count([f for f in ds if _member(f, dp)])==_count(ds))
def spine_write_allowed(engine, field, joints):
    _run_stamp(); return _flag(str(joints.get(engine))==str(field))
def tool_change_requires_approval(old_hash, new_hash): _run_stamp(); return _flag(str(old_hash)!=str(new_hash))
def total_payload(values): _run_stamp(); return _sum(values)
def max_payload(values): _run_stamp(); return _max(values) if _flag(_count(values)>0) else _wi(0)
def count_routes_served(routes, served): _run_stamp(); return _count([r for r in served if _member(r, routes)])
def first_route(routes): _run_stamp(); return routes[0] if routes else ""
def ui_imports_plugin(imports): _run_stamp(); return _flag(_count([i for i in imports if _flag("plugin" in str(i))])>0)
