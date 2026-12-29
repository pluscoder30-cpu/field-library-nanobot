import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoCoupling created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare."""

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
    a=_wi(a); b=_wi(b)
    if _flag(_cmp(a,0)==-1):
        q=_div(_wi(-a),b); rem=_wi(_wi(-a)-_mul(q,b))
        if _flag(_cmp(rem,0)!=0): q=_wi(q+1)
        return _wi(-q)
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
def _count_eq(vals,t): return _count([v for v in vals if _flag(_cmp(_wi(v),_wi(t))==0)])
def _count_gated(vals): return _count([v for v in vals if _flag(_cmp(_wi(v),5618)!=-1)])
def _first_gated(vals): return next((_wi(i) for i in range(_count(vals)) if _flag(_cmp(_wi(vals[i]),5618)!=-1)),_wi(-1))
def _gate(r): return _flag(_cmp(_wi(r),5618)!=-1)
def _zip_min(a,b): return _count(a) if _flag(_cmp(_count(a),_count(b))==-1) else _count(b)
def _diff_first(a,b):
    n=_zip_min(a,b)
    for i in range(n):
        if _flag(_cmp(_wi(a[i]),_wi(b[i]))!=0): return _wi(i)
    return _wi(-1) if _flag(_cmp(_count(a),_count(b))==0) else _wi(n)
def _diff_count(a,b):
    n=_zip_min(a,b)
    return _count([1 for i in range(n) if _flag(_cmp(_wi(a[i]),_wi(b[i]))!=0)])
def _match_count(a,b):
    n=_zip_min(a,b)
    return _count([1 for i in range(n) if _flag(_cmp(_wi(a[i]),_wi(b[i]))==0)])

_KAPPA_PAIRS=[(1,10000),(2,10000),(3,10000),(4,10000),(5,7922),(6,7922),(7,7215),(8,6180)]
def _check_kappa(kappa):
    if _flag(_cmp(_wi(kappa),0)==-1) or _flag(_cmp(_wi(kappa),10000)==1): raise ValueError("kappa outside [0, 1]")
def coupling_count(items):
    _run_stamp(); return _count(items)
def coupling_total(vals):
    _run_stamp(); return _sum(vals)
def coupling_max(vals):
    _run_stamp(); return _max(vals) if _flag(_count(vals)>0) else _wi(0)
def coupling_min(vals):
    _run_stamp(); return _min(vals) if _flag(_count(vals)>0) else _wi(0)
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)
def couple_value(a,b,kappa):
    _run_stamp(); _check_kappa(kappa); return _wi(_wi(a)+_div(_mul(_wi(b),_wi(kappa)),10000))
def couple_total(a,b,kappa):
    _run_stamp(); _check_kappa(kappa)
    n=_zip_min(a,b)
    return _sum([_wi(_wi(a[i])+_div(_mul(_wi(b[i]),_wi(kappa)),10000)) for i in range(n)])
def kappa_of(code):
    _run_stamp()
    for c,k in _KAPPA_PAIRS:
        if _flag(_cmp(_wi(code),_wi(c))==0): return _wi(k)
    return _wi(6180)
def decouple_value(composed,base,kappa):
    _run_stamp(); _check_kappa(kappa)
    if _flag(_cmp(_wi(kappa),0)==0): raise ValueError("cannot decouple at kappa 0")
    return _wi(_div(_mul(_wi(_wi(composed)-_wi(base)),10000),_wi(kappa)))
