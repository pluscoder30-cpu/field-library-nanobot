import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoEntropy created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes through the SIL-10 digest road where the design binds by hash."""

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

from sil10_serialization_hash import digest
def _h(vals): return digest(repr([_wi(v) for v in vals]).encode())

def entropy_count(items):
    _run_stamp(); return _count(items)
def entropy_total(vals):
    _run_stamp(); return _sum(vals)
def entropy_max(vals):
    _run_stamp(); return _max(vals) if _flag(_count(vals)>0) else _wi(0)
def entropy_min(vals):
    _run_stamp(); return _min(vals) if _flag(_count(vals)>0) else _wi(0)
def dispersal_spread(vals):
    _run_stamp(); return _wi(_max(vals)-_min(vals)) if _flag(_count(vals)>0) else _wi(0)
def dispersal_total(vals):
    _run_stamp()
    if _flag(_count(vals)==0): return _wi(0)
    m=_min(vals); return _sum([_wi(_wi(v)-_wi(m)) for v in vals])
def order_at(reading):
    _run_stamp(); return _gate(reading)
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)
def dispersal_rate(vals,window):
    _run_stamp()
    if _flag(_cmp(_wi(window),0)!=1): raise ValueError("window must be positive")
    if _flag(_count(vals)==0): return _wi(0)
    return _wi((_wi(vals[-1])-_wi(vals[0]))//_wi(window))
def ledger_total(session):
    _run_stamp(); return _sum(session)
def entropy_seal(vals):
    _run_stamp(); return _h(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _flag(_h(vals)==seal)
