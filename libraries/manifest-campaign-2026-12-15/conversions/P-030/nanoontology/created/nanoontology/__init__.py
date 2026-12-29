import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoOntology created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; seals through the SIL-10 road fed the reference's own byte forms."""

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
    a=_wi(a); b=_wi(b)
    if _flag(_cmp(b,0)==-1): return _wi(-_mul(a,_wi(-b)))
    parts=[]
    for _ in range(b): parts.append(a)
    return _sum(parts)
def _div(a,b):
    a=_wi(a); b=_wi(b)
    if _flag(_cmp(b,0)!=1): raise ValueError("divisor must be positive")
    if _flag(_cmp(a,0)==-1):
        q=_div(_wi(-a),b); rem=_wi(_wi(-a)-_mul(q,b))
        if _flag(_cmp(rem,0)!=0): q=_wi(q+1)
        return _wi(-q)
    q=[]; rem=_wi(a)
    while _flag(_cmp(rem,b)!=-1):
        rem=_wi(rem-b); q.append(1)
    return _count(q)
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
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)

NAMES=["Fe3O4","Ag","Au","ZnO","TiO2","TiAgAu","CeO2","Si"]
CLASSES=[1,1,1,1,2,2,2,3]
RUNGS=[3,3,4,4,5,5,6,2]
PAIRS=[(1,0),(2,0),(5,1),(5,2),(6,3)]
def _tid(name):
    if name not in NAMES: raise ValueError(f"unresolved term: {name}")
    return _wi(NAMES.index(name)+1)
def term_id(name):
    _run_stamp(); return _tid(name)
def term_name(i):
    _run_stamp()
    if _flag(_cmp(_wi(i),1)==-1) or _flag(_cmp(_wi(i),_count(NAMES))==1): raise ValueError("term id out of range")
    return NAMES[_wi(i)-1]
def class_of(name):
    _run_stamp(); return _wi(CLASSES[_wi(_tid(name)-1)])
def rung_of(name):
    _run_stamp(); return _wi(RUNGS[_wi(_tid(name)-1)])
def part_of(child,parent):
    _run_stamp(); return _flag((_wi(_tid(child)-1),_wi(_tid(parent)-1)) in PAIRS)
def spine_record(name):
    _run_stamp(); i=_tid(name); return (_wi(i),_wi(CLASSES[_wi(i-1)]),_wi(RUNGS[_wi(i-1)]))
def resolve_count(names):
    _run_stamp()
    for n in names: _tid(n)
    return _count(names)
def spine_total(names):
    _run_stamp(); return _sum([_tid(n) for n in names])
def _h(ids): return digest(repr([_wi(v) for v in ids]).encode())
def ontology_seal(names):
    _run_stamp(); return _h([_tid(n) for n in names])
def seal_matches(names,seal):
    _run_stamp(); return _flag(_h([_tid(n) for n in names])==seal)
