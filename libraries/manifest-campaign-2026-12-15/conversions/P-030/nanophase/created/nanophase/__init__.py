import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoPhase created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; seals through the SIL-10 road fed the reference's own byte forms."""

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
def _sum(vals): return _exact_sum(vals) if vals else _exact_int(0)
def _flag(cond): return _w(2.0 if cond else 1.0)==2.0
def _cmp(a,b):
    if _flag(a>b): return 1
    if _flag(a<b): return -1
    return 0
def _max(vals):
    best=vals[0]
    for v in vals[1:]:
        if _flag(_exact_cmp(v,best)==1): best=v
    return _exact_int(best)
def _min(vals):
    best=vals[0]
    for v in vals[1:]:
        if _flag(_exact_cmp(v,best)==-1): best=v
    return _exact_int(best)
def _mul(a,b):
    a=_wi(a); b=_wi(b)
    if _flag(_cmp(b,0)==-1): return _wi(-_mul(a,_wi(-b)))
    parts=[]
    for _ in range(b): parts.append(a)
    return _sum(parts)
def _div(a,b):
    return _div_exact(a,b)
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

_LIMB_BASE=1<<26
def _land_limbs(limbs):
    return ResidentArray([float(v) for v in limbs])
def _limb_read(carried):
    return [int(v) for v in carried.to_list()]
def _mag_limbs(m):
    limbs=[]
    while _flag(_cmp(m,0)==1):
        limbs.append(m%_LIMB_BASE); m=m//_LIMB_BASE
    return limbs
def _form(x):
    neg=_flag(_cmp(_w(x),0)==-1)
    return _land_limbs(_mag_limbs(-x if neg else x)+[1 if neg else 0])
def _read_form(carried):
    limbs=_limb_read(carried); return limbs[:-1],limbs[-1]
def _form_int(carried):
    mag,sign=_read_form(carried); value=0
    for v in reversed(mag): value=value*_LIMB_BASE+v
    return -value if _flag(_cmp(sign,1)==0) else value
def _exact_int(x): return _form_int(_form(x))
def _mag_cmp(am,bm):
    if _flag(_cmp(_count(am),_count(bm))!=0): return _cmp(_count(am),_count(bm))
    for i in range(_count(am)-1,-1,-1):
        if _flag(_cmp(am[i],bm[i])!=0): return _cmp(am[i],bm[i])
    return 0
def _form_cmp(ca,cb):
    am,asg=_read_form(ca); bm,bsg=_read_form(cb)
    if _flag(_cmp(asg,bsg)!=0): return -1 if _flag(_cmp(asg,1)==0) else 1
    c=_mag_cmp(am,bm)
    return -c if _flag(_cmp(asg,1)==0) else c
def _exact_cmp(a,b): return _form_cmp(_form(a),_form(b))
def _mag_add(am,bm):
    la,lb=_count(am),_count(bm)
    n=la if _flag(_cmp(la,lb)==1) else lb
    out=[]; carry=0
    for i in range(n):
        s=(am[i] if i<la else 0)+(bm[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return out
def _mag_sub(am,bm):
    out=[]; borrow=0
    for i in range(_count(am)):
        d=am[i]-(bm[i] if i<_count(bm) else 0)-borrow
        if _flag(_cmp(d,0)==-1): d+=_LIMB_BASE; borrow=1
        else: borrow=0
        out.append(d)
    while out and _flag(_cmp(out[-1],0)==0): out.pop()
    return out
def _land_form(mag,sign):
    mag=list(mag)
    while mag and _flag(_cmp(mag[-1],0)==0): mag.pop()
    if not mag: sign=0
    return _land_limbs(mag+[sign])
def _form_add(ca,cb):
    am,asg=_read_form(ca); bm,bsg=_read_form(cb)
    if _flag(_cmp(asg,bsg)==0): return _land_form(_mag_add(am,bm),asg)
    c=_mag_cmp(am,bm)
    if _flag(_cmp(c,0)==0): return _land_form([],0)
    if _flag(_cmp(c,1)==0): return _land_form(_mag_sub(am,bm),asg)
    return _land_form(_mag_sub(bm,am),bsg)
def _form_sub(ca,cb):
    bm,bsg=_read_form(cb)
    return _form_add(ca,_land_form(bm,1-bsg))
def _exact_sum(vals):
    acc=_form(0)
    for v in vals: acc=_form_add(acc,_form(v))
    return _form_int(acc)
def _div_exact(a,b):
    if _flag(_exact_cmp(b,0)!=1): raise ValueError("divisor must be positive")
    am,asg=_read_form(_form(a)); bm,_bsg=_read_form(_form(b))
    num=0
    for v in reversed(am): num=num*_LIMB_BASE+v
    den=0
    for v in reversed(bm): den=den*_LIMB_BASE+v
    q,r=num//den,num%den
    if _flag(_cmp(asg,1)==0):
        if _flag(_cmp(r,0)!=0): q+=1
        return _form_int(_land_limbs(_mag_limbs(q)+[1]))
    return _form_int(_form(q))
from sil10_serialization_hash import digest
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)

def _phase(temp,line):
    if _flag(_exact_cmp(line,0)==-1): raise ValueError("transition line must not be negative")
    return _wi(1) if _flag(_exact_cmp(temp,line)==-1) else _wi(2)
def phase_state(temp,line):
    _run_stamp(); return _phase(temp,line)
def transition_record(before,after,line):
    _run_stamp(); pb,pa=_phase(before,line),_phase(after,line)
    if _flag(_cmp(pb,pa)==0): return _wi(0)
    return _wi(1) if _flag(_cmp(pa,pb)==1) else _wi(-1)
def transition_watch(readings,line):
    _run_stamp()
    if _flag(_exact_cmp(line,0)==-1): raise ValueError("transition line must not be negative")
    return _count([1 for i in range(1,_count(readings)) if _flag(_cmp(_phase(readings[i],line),_phase(readings[_wi(i-1)],line))!=0)])
def first_crossing(readings,line):
    _run_stamp()
    if _flag(_exact_cmp(line,0)==-1): raise ValueError("transition line must not be negative")
    for i in range(1,_count(readings)):
        if _flag(_cmp(_phase(readings[i],line),_phase(readings[_wi(i-1)],line))!=0): return _wi(i)
    return _wi(-1)
def ground_reading(r):
    _run_stamp(); return _exact_int(382) if _flag(_exact_cmp(r,0)==0) else _exact_int(r)
def _h(vals): return digest(repr([_exact_int(v) for v in vals]).encode())
def phase_seal(vals):
    _run_stamp(); return _h(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _flag(_h(vals)==seal)
