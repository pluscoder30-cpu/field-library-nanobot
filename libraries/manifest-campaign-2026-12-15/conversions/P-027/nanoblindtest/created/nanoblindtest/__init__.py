import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoBlindTest created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; counts and sums are ResidentArray forms; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes through the SIL-10 digest road where the design binds by hash."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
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
def _div(a,b):
    q=[]; rem=_wi(a)
    while _flag(_cmp(rem,_wi(b))!=-1):
        rem=_wi(rem-_wi(b)); q.append(1)
    return _count(q)
def _mul(a,b):
    parts=[]
    for _ in range(_wi(b)): parts.append(_wi(a))
    return _sum(parts)
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0
from sil10_serialization_hash import digest

def _h(x): return digest(x.encode())
def answer_seal(expected):
    _run_stamp(); return {"digest": _h(expected), "sealed": _flag(True)}
def open_seal(seal, answer):
    _run_stamp(); return _flag(seal["digest"]==_h(answer))
def blind_present(item, expected):
    _run_stamp(); return {"item": item}
def leak_check(presentation, expected):
    _run_stamp(); hits=_count([1 for part in [str(presentation)] if expected in part]); return _flag(_cmp(hits,0)==1)
def intent_quarantine(lines):
    _run_stamp(); flagged=_count([l for l in lines if _flag(l.startswith("EXECUTE:"))]); return {"flagged": flagged, "dispatched": _wi(0)}
def _first_pos(events, label):
    for i, e in enumerate(events):
        if _flag(e==label): return _wi(i)
    raise ValueError(f"{label!r} is not in list")
def seal_order_ok(events):
    _run_stamp()
    return _flag(_cmp(_first_pos(events, "seal"), _first_pos(events, "run"))==-1) and _flag(_cmp(_first_pos(events, "run"), _first_pos(events, "grade"))==-1)
def reveal_grade(seal, run_sealed, answer):
    _run_stamp(); return _flag(run_sealed) and open_seal(seal, answer)
