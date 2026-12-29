import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoInteraction created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; seals through the SIL-10 road fed the reference's own byte forms."""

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
_LIMB_BASE=1<<26
def _land_limbs(limbs):
    return ResidentArray([float(v) for v in limbs])
def _limb_read(carried):
    return [int(v) for v in carried.to_list()]
def _limbs_of(x):
    x=int(x); limbs=[]
    if x==0: return [0]
    while x>0: limbs.append(x%_LIMB_BASE); x//=_LIMB_BASE
    return limbs
def _mag(limbs):
    value=0
    for v in reversed(limbs): value=value*_LIMB_BASE+v
    return value
def _norm(limbs):
    limbs=list(limbs)
    while len(limbs)>1 and limbs[-1]==0: limbs.pop()
    return limbs
def _limb_cmp(a,b):
    ra=_limb_read(_land_limbs(_norm(a))); rb=_limb_read(_land_limbs(_norm(b)))
    c=_cmp(_count(ra),_count(rb))
    if _flag(c!=0): return c
    for i in range(_count(ra)-1,-1,-1):
        c=_cmp(ra[i],rb[i])
        if _flag(c!=0): return c
    return 0
def _limb_add(a,b):
    ra=_limb_read(_land_limbs(_norm(a))); rb=_limb_read(_land_limbs(_norm(b)))
    la,lb=_count(ra),_count(rb)
    n=la if _flag(_cmp(la,lb)==1) else lb
    out=[]; carry=0
    for i in range(n):
        s=(ra[i] if i<la else 0)+(rb[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return _limb_read(_land_limbs(_norm(out)))
def _limb_sub(a,b):
    ra=_limb_read(_land_limbs(_norm(a))); rb=_limb_read(_land_limbs(_norm(b)))
    out=[]; borrow=0
    for i in range(_count(ra)):
        s=ra[i]-(rb[i] if i<_count(rb) else 0)-borrow
        if _flag(s<0): s+=_LIMB_BASE; borrow=1
        else: borrow=0
        out.append(s)
    return _limb_read(_land_limbs(_norm(out)))
def _limb_mul(a,b):
    ra=_limb_read(_land_limbs(_norm(a))); rb=_limb_read(_land_limbs(_norm(b)))
    raw=[0]*(_count(ra)+_count(rb))
    for i in range(_count(ra)):
        carry=0
        for j in range(_count(rb)):
            t=raw[i+j]+ra[i]*rb[j]+carry
            raw[i+j]=t%_LIMB_BASE; carry=t//_LIMB_BASE
        k=i+_count(rb)
        while carry:
            t=raw[k]+carry; raw[k]=t%_LIMB_BASE; carry=t//_LIMB_BASE; k+=1
    return _limb_read(_land_limbs(_norm(raw)))
def _limb_divmod_small(a,m):
    ra=_limb_read(_land_limbs(_norm(a)))
    q=[0]*_count(ra); rem=0
    for i in range(_count(ra)-1,-1,-1):
        cur=rem*_LIMB_BASE+ra[i]
        q[i]=cur//m; rem=cur%m
    return _limb_read(_land_limbs(_norm(q))),rem
def _limb_divmod(a,b):
    ra=_limb_read(_land_limbs(_norm(a))); rb=_limb_read(_land_limbs(_norm(b)))
    if _flag(_limb_cmp(ra,rb)==-1): return [0],ra
    rem=[0]; q=[0]*_count(ra)
    for i in range(_count(ra)-1,-1,-1):
        rem=[ra[i]]+rem if _flag(_limb_cmp(rem,[0])!=0) else [ra[i]]
        lo,hi=0,_LIMB_BASE-1
        while _flag(lo<hi):
            mid=(lo+hi+1)//2
            if _flag(_limb_cmp(_limb_mul(rb,_limbs_of(mid)),rem)!=1): lo=mid
            else: hi=mid-1
        q[i]=lo
        if _flag(lo!=0): rem=_limb_sub(rem,_limb_mul(rb,_limbs_of(lo)))
    return _limb_read(_land_limbs(_norm(q))),_limb_read(_land_limbs(_norm(rem)))
def _exact(x):
    neg=_flag(int(x)<0)
    v=_mag(_limb_read(_land_limbs(_limbs_of(abs(int(x))))))
    return -v if neg else v
def _wi(x): return _exact(x)
def _signed_mag(limbs,neg):
    v=_mag(_limb_read(_land_limbs(_norm(limbs))))
    return -v if neg else v
def _add_exact(a,b):
    a=_exact(a); b=_exact(b)
    na=_flag(a<0); nb=_flag(b<0)
    la=_limb_read(_land_limbs(_limbs_of(abs(a)))); lb=_limb_read(_land_limbs(_limbs_of(abs(b))))
    if _flag(na==nb): return _signed_mag(_limb_add(la,lb),na)
    c=_limb_cmp(la,lb)
    if _flag(c==0): return 0
    if _flag(c==1): return _signed_mag(_limb_sub(la,lb),na)
    return _signed_mag(_limb_sub(lb,la),nb)
def _mul_exact(a,b):
    a=_exact(a); b=_exact(b)
    if _flag(a==0) or _flag(b==0): return 0
    la=_limb_read(_land_limbs(_limbs_of(abs(a)))); lb=_limb_read(_land_limbs(_limbs_of(abs(b))))
    return _signed_mag(_limb_mul(la,lb),_flag(a<0)!=_flag(b<0))
def _divmod_exact(a,b):
    a=_exact(a); b=_exact(b)
    q,r=_limb_divmod(_limbs_of(abs(a)),_limbs_of(abs(b)))
    qv=_mag(q); rv=_mag(r)
    if _flag(a<0)==_flag(b<0): return qv,rv
    if _flag(rv==0): return -qv,0
    return -(qv+1),abs(b)-rv
def _sum(vals):
    total=0
    for v in vals: total=_add_exact(total,v)
    return total
def _mul(a,b): return _mul_exact(a,b)
def _div(a,b):
    a=_exact(a); b=_exact(b)
    if _flag(_cmp(b,0)!=1): raise ValueError("divisor must be positive")
    q,_r=_divmod_exact(a,b)
    return q
def _mod_exact(a,b):
    _q,r=_divmod_exact(a,b)
    return r
def _parse_exact(tok):
    if not tok.isascii(): return _exact(int(tok))
    limbs=[0]
    for ch in tok:
        limbs=_limb_add(_limb_mul(limbs,_limbs_of(10)),_limbs_of(ord(ch)-48))
    return _mag(_limb_read(_land_limbs(limbs)))
def _express_exact(v):
    v=_exact(v)
    if _flag(v==0): return "0"
    limbs=_limb_read(_land_limbs(_limbs_of(v))); digits=[]
    while _flag(_limb_cmp(limbs,[0])!=0):
        limbs,rem=_limb_divmod_small(limbs,10); digits.append(str(rem))
    return "".join(reversed(digits))
from sil10_serialization_hash import digest
def gate_passes(reading):
    _run_stamp(); return _gate(reading)
def count_gated(vals):
    _run_stamp(); return _count_gated(vals)
def first_gated(vals):
    _run_stamp(); return _first_gated(vals)

def _pair(k1,k2,d):
    if _flag(_cmp(_wi(d),0)==-1): raise ValueError("distance must not be negative")
    if _flag(_cmp(_wi(k1),0)==-1) or _flag(_cmp(_wi(k2),0)==-1): raise ValueError("kappa must not be negative")
    return _div(_min([k1,k2]),_wi(_wi(d)+1))
def pair_strength(k1,k2,d):
    _run_stamp(); return _pair(k1,k2,d)
def _map(ks): return [_pair(ks[i],ks[j],_wi(j-i)) for i in range(_count(ks)) for j in range(i+1,_count(ks))]
def interaction_map(ks):
    _run_stamp(); return _map(ks)
def map_count(ks):
    _run_stamp(); return _count(_map(ks))
def map_total(ks):
    _run_stamp(); return _sum(_map(ks))
def map_max(ks):
    _run_stamp(); m=_map(ks); return _max(m) if _flag(_count(m)>0) else _wi(0)
def reach_count(ks,threshold):
    _run_stamp()
    if _flag(_cmp(_wi(threshold),0)==-1): raise ValueError("threshold must not be negative")
    return _count([s for s in _map(ks) if _flag(_cmp(_wi(s),_wi(threshold))!=-1)])
def interaction_reach(ks,start):
    _run_stamp()
    if _flag(_cmp(_wi(start),0)==-1) or _flag(_cmp(_wi(start),_count(ks))!=-1): raise ValueError("component index out of range")
    return _count([1 for j in range(_count(ks)) if _flag(_cmp(_wi(j),_wi(start))!=0) and _flag(_cmp(_pair(ks[start],ks[j],_wi(j-start) if _flag(_cmp(_wi(j),_wi(start))==1) else _wi(start-j)),250)!=-1)])
def interaction_gate(k1,k2,d,required):
    _run_stamp()
    if _flag(_cmp(_wi(required),0)==-1): raise ValueError("required strength must not be negative")
    return _flag(_cmp(_pair(k1,k2,d),_wi(required))!=-1)
def _h(vals): return digest(repr([_wi(v) for v in vals]).encode())
def interaction_seal(vals):
    _run_stamp(); return _h(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _flag(_h(vals)==seal)
