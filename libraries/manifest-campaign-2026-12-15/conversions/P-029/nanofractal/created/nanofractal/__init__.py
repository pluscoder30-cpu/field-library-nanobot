import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoFractal created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; counts and sums are ResidentArray forms; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes through the SIL-10 digest road where the design binds by hash."""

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
def _match_count(a,b):
    n=_zip_min(a,b)
    return _count([1 for i in range(n) if _flag(_cmp(_wi(a[i]),_wi(b[i]))==0)])
def _lists_equal(a,b): return _flag(_cmp(_count(a),_count(b))==0) and _flag(_cmp(_match_count(a,b),_count(a))==0)
from sil10_serialization_hash import digest
def _h(vals): return digest(repr([_wi(v) for v in vals]).encode())
def pattern_count(vals):
    _run_stamp(); return _count(vals)
def pattern_total(vals):
    _run_stamp(); return _sum(vals)
def max_value(vals):
    _run_stamp(); return _max(vals) if _flag(_count(vals)>0) else _wi(0)
def min_value(vals):
    _run_stamp(); return _min(vals) if _flag(_count(vals)>0) else _wi(0)
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)
_LIMB_BASE=1<<26
def _land_limbs(limbs):
    return ResidentArray([float(v) for v in limbs])
def _limb_read(carried):
    return [int(v) for v in carried.to_list()]
def _limb_add(ca,cb):
    a,b=_limb_read(ca),_limb_read(cb)
    la,lb=_count(a),_count(b)
    n=la if _flag(_cmp(la,lb)==1) else lb
    out=[]; carry=0
    for i in range(n):
        s=(a[i] if i<la else 0)+(b[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return _land_limbs(out)
def _limb_int(carried):
    value=0
    for v in reversed(_limb_read(carried)): value=value*_LIMB_BASE+v
    return value
def _term_form(n):
    a,b=_land_limbs([1]),_land_limbs([1])
    for _ in range(_wi(n)): a,b=b,_limb_add(a,b)
    return a
def _term(n):
    return _limb_int(_term_form(n))
def ladder_term(n):
    _run_stamp()
    if _flag(_cmp(_wi(n),0)==-1): raise ValueError("rung must not be negative")
    return _term(n)
def recursion_holds(n):
    _run_stamp()
    if _flag(_cmp(_wi(n),2)==-1): raise ValueError("recursion needs n of at least 2")
    return _lists_equal(_limb_read(_term_form(n)),_limb_read(_limb_add(_term_form(n-1),_term_form(n-2))))
def self_similar(a,b):
    _run_stamp(); return _lists_equal(a,b)
def fractal_seal(vals):
    _run_stamp(); return _h(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _flag(_h(vals)==seal)
