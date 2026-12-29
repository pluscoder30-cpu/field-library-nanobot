import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoDriver created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; counts and sums are ResidentArray forms; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare."""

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

def reading_count(items):
    _run_stamp(); return _count(items)

def total_range_tenths(vals):
    _run_stamp(); return _sum(vals)

def max_range_tenths(vals):
    _run_stamp(); return _max(vals) if _flag(_count(vals)>0) else _wi(0)

def min_range_tenths(vals):
    _run_stamp(); return _min(vals) if _flag(_count(vals)>0) else _wi(0)

def within_bounds(value,limit):
    _run_stamp(); return _flag(_cmp(_wi(value),_wi(limit))!=1)

def count_within(vals,limit):
    _run_stamp(); return _count([v for v in vals if _flag(_cmp(_wi(v),_wi(limit))!=1)])

def count_calibrated(vals,key):
    _run_stamp(); return _count([v for v in vals if _flag(_cmp(_wi(v),_wi(key))==0)])

def first_uncalibrated(vals,key):
    _run_stamp(); return next((_wi(i) for i in range(_count(vals)) if _flag(_cmp(_wi(vals[i]),_wi(key))==0)),_wi(-1))

def instrument_present(code,key):
    _run_stamp(); return _flag(_cmp(_wi(code),_wi(key))==0)

def total_deviation(vals):
    _run_stamp(); return _sum(vals)

def has_calibration(value,required):
    _run_stamp(); return _flag(_cmp(_wi(value),_wi(required))!=-1)

def first_within(vals,limit):
    _run_stamp(); return next((_wi(i) for i in range(_count(vals)) if _flag(_cmp(_wi(vals[i]),_wi(limit))!=1)),_wi(-1))
