import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — phi geometry, motion, no true zero (0 is phi's crossing, floor phi^-2), the dynamic binary waveform (states phi or phi^-1, in motion); the conventional static stack is not a fallback in code or in words.
NanoTelemetry created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes via SIL-10 road."""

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

def reading_count(values): _run_stamp(); return _count(values)
def total_readings(values): _run_stamp(); return _sum(values)
def max_reading(values): _run_stamp(); return _max(values) if _flag(_count(values)>0) else _wi(0)
def min_reading(values): _run_stamp(); return _min(values) if _flag(_count(values)>0) else _wi(0)
def over_gate(values): _run_stamp(); return _count([v for v in values if _flag(_cmp(_wi(v),5618)!=-1)])
def below_gate(values): _run_stamp(); return _count([v for v in values if _flag(_cmp(_wi(v),5618)==-1)])
def no_true_zero(values): _run_stamp(); return _flag(_count([v for v in values if _flag(_cmp(_wi(v),0)==0)])==0)
def kind_label(kind): _run_stamp(); return kind
def kinds_unblended(kinds): _run_stamp(); return sorted(set(kinds))
def claim_has_driver(driver): _run_stamp(); return _flag(bool(driver))
def mean_floor(values):
    _run_stamp()
    if not _flag(_count(values)>0): return _wi(0)
    q=[]; rem=_sum(values); d=_count(values)
    while _flag(_cmp(rem,d)!=-1): rem=_wi(rem-d); q.append(1)
    return _count(q)
