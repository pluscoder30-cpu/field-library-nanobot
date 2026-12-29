import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoBlueprintCompiler created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare. Exact integers are carried in the form's integer-exact leg: a ResidentArray of base-2^26 limbs (sign first, magnitude little-endian), every limb far below 2^53 so its float carriage is exact; arithmetic and judgements run limb-wise over the exact read-backs, so integers stay exact past 2^53."""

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
def _flag(cond): return _w(2.0 if cond else 1.0)==2.0
def _cmp(a,b):
    if _flag(a>b): return 1
    if _flag(a<b): return -1
    return 0
_LIMB_BASE=1<<26
def _land_limbs(limbs): return ResidentArray([float(v) for v in limbs])
def _limb_read(carried): return [int(v) for v in carried.to_list()]
def _form(x):
    m=x; neg=1 if _flag(_cmp(m,0)==-1) else 0
    if neg: m=-m
    limbs=[]
    while _flag(m>0): limbs.append(m%_LIMB_BASE); m//=_LIMB_BASE
    if not limbs: limbs=[0]
    return _land_limbs([neg]+limbs)
def _form_int(carried):
    rb=_limb_read(carried); v=0
    for limb in reversed(rb[1:]): v=v*_LIMB_BASE+limb
    return -v if _flag(rb[0]==1) else v
def _xi(x): return _form_int(_form(x))
def _mag_cmp(a,b):
    la,lb=_count(a),_count(b)
    if _flag(_cmp(la,lb)!=0): return _cmp(la,lb)
    for i in range(la-1,-1,-1):
        if _flag(_cmp(a[i],b[i])!=0): return _cmp(a[i],b[i])
    return 0
def _form_cmp(ca,cb):
    ra,rb=_limb_read(ca),_limb_read(cb)
    if _flag(_cmp(ra[0],rb[0])!=0): return _cmp(rb[0],ra[0])
    m=_mag_cmp(ra[1:],rb[1:])
    return -m if _flag(ra[0]==1) else m
def _xcmp(a,b): return _form_cmp(_form(a),_form(b))
def _mag_trim(a):
    out=list(a)
    while _flag(_count(out)>1) and _flag(out[-1]==0): out.pop()
    return out
def _mag_add(a,b):
    la,lb=_count(a),_count(b); n=la if _flag(_cmp(la,lb)==1) else lb
    out=[]; carry=0
    for i in range(n):
        s=(a[i] if i<la else 0)+(b[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return out
def _mag_sub(a,b):
    out=[]; borrow=0; lb=_count(b)
    for i in range(_count(a)):
        s=a[i]-(b[i] if i<lb else 0)-borrow
        if _flag(s<0): s+=_LIMB_BASE; borrow=1
        else: borrow=0
        out.append(s)
    return _mag_trim(out)
def _form_add(ca,cb):
    ra,rb=_limb_read(ca),_limb_read(cb)
    if _flag(ra[0]==rb[0]): return _land_limbs([ra[0]]+_mag_add(ra[1:],rb[1:]))
    m=_mag_cmp(ra[1:],rb[1:])
    if _flag(m==0): return _land_limbs([0,0])
    if _flag(m==1): return _land_limbs([ra[0]]+_mag_sub(ra[1:],rb[1:]))
    return _land_limbs([rb[0]]+_mag_sub(rb[1:],ra[1:]))
def _form_neg(ca):
    rb=_limb_read(ca)
    if _flag(_count(rb)==2) and _flag(rb[1]==0): return _land_limbs([0,0])
    return _land_limbs([1-rb[0]]+rb[1:])
def _form_sub(ca,cb): return _form_add(ca,_form_neg(cb))
def _xadd(a,b): return _form_int(_form_add(_form(a),_form(b)))
def _xsub(a,b): return _form_int(_form_sub(_form(a),_form(b)))
def _sum(vals):
    acc=_form(0)
    for v in vals: acc=_form_add(acc,_form(v))
    return _form_int(acc)
def _max(vals):
    best=_form(vals[0])
    for v in vals[1:]:
        if _flag(_form_cmp(_form(v),best)==1): best=_form(v)
    return _form_int(best)
def _min(vals):
    best=_form(vals[0])
    for v in vals[1:]:
        if _flag(_form_cmp(_form(v),best)==-1): best=_form(v)
    return _form_int(best)
def _mag_mul(a,b):
    la,lb=_count(a),_count(b); out=[0]*(la+lb)
    for i in range(la):
        carry=0
        for j in range(lb):
            s=out[i+j]+a[i]*b[j]+carry; out[i+j]=s%_LIMB_BASE; carry=s//_LIMB_BASE
        k=i+lb
        while carry: s=out[k]+carry; out[k]=s%_LIMB_BASE; carry=s//_LIMB_BASE; k+=1
    return _mag_trim(out)
def _form_mul(ca,cb):
    ra,rb=_limb_read(ca),_limb_read(cb); limbs=_mag_mul(ra[1:],rb[1:])
    if _flag(_count(limbs)==1) and _flag(limbs[0]==0): return _land_limbs([0,0])
    return _land_limbs([(1 if _flag(ra[0]!=rb[0]) else 0)]+limbs)
def _mul(a,b): return _form_int(_form_mul(_form(a),_form(b)))
def _mag_int(limbs):
    v=0
    for limb in reversed(limbs): v=v*_LIMB_BASE+limb
    return v
def _mag_mul_small(a,d):
    if _flag(d==0): return [0]
    out=[]; carry=0
    for limb in a:
        s=limb*d+carry; out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    while carry: out.append(carry%_LIMB_BASE); carry//=_LIMB_BASE
    return out
def _mag_divmod(a,b):
    if _flag(_mag_cmp(a,b)==-1): return [0],_mag_trim(a)
    bi=_mag_int(b); q=[0]*_count(a); rem=[0]
    for i in range(_count(a)-1,-1,-1):
        rem=_mag_trim([a[i]]+rem); d=_mag_int(rem)//bi; q[i]=d
        if _flag(d!=0): rem=_mag_sub(rem,_mag_mul_small(b,d))
    return _mag_trim(q),rem
def _div(a,b):
    ra,rb=_limb_read(_form(a)),_limb_read(_form(b))
    q,r=_mag_divmod(ra[1:],rb[1:])
    if _flag(ra[0]==rb[0]): return _form_int(_land_limbs([0]+q))
    if _flag(_count(r)==1) and _flag(r[0]==0): return _form_int(_land_limbs([1]+q))
    return _form_int(_land_limbs([1]+_mag_add(q,[1])))
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0
def _count_eq(vals,t): return _count([v for v in vals if _flag(_xcmp(v,t)==0)])
def _count_gated(vals): return _count([v for v in vals if _flag(_xcmp(v,5618)!=-1)])
def _first_gated(vals): return next((_wi(i) for i in range(_count(vals)) if _flag(_xcmp(vals[i],5618)!=-1)),_wi(-1))
def _gate(r): return _flag(_xcmp(r,5618)!=-1)
def _zip_min(a,b): return _count(a) if _flag(_cmp(_count(a),_count(b))==-1) else _count(b)
def _diff_first(a,b):
    n=_zip_min(a,b)
    for i in range(n):
        if _flag(_xcmp(a[i],b[i])!=0): return _wi(i)
    return _wi(-1) if _flag(_cmp(_count(a),_count(b))==0) else _wi(n)
def _diff_count(a,b):
    n=_zip_min(a,b)
    return _count([1 for i in range(n) if _flag(_xcmp(a[i],b[i])!=0)])
def _match_count(a,b):
    n=_zip_min(a,b)
    return _count([1 for i in range(n) if _flag(_xcmp(a[i],b[i])==0)])


from sil10_serialization_hash import digest
def _h(vals): return digest(repr([_xi(v) for v in vals]).encode())
def _h2(a,b): return digest(repr([[_xi(v) for v in a],[_xi(v) for v in b]]).encode())


def program_count(steps):
    _run_stamp()
    if _flag(_cmp(_count(steps)%4,0)!=0): raise ValueError("program form refused")
    return _wi(_div(_count(steps),4))
def program_total(steps):
    _run_stamp(); return _sum(steps)
def _validate(steps):
    if _flag(_cmp(_count(steps)%4,0)!=0): raise ValueError("program form refused")
    for i in range(0,_count(steps),4):
        tf,rf,df=_form(steps[i]),_form(steps[i+1]),_form(steps[i+2])
        if _flag(_form_cmp(tf,_form(1))==-1) or _flag(_form_cmp(tf,_form(7))==1): raise ValueError("technique outside law")
        if _flag(_form_cmp(rf,_form(0))==0): raise ValueError("rung 0 refused")
        if _flag(_form_cmp(rf,_form(0))==-1) or _flag(_form_cmp(rf,_form(9))==1): raise ValueError("rung outside law")
        if _flag(_form_cmp(df,_form(0))==0): raise ValueError("digit 0 refused")
        if _flag(_form_cmp(df,_form(0))==-1) or _flag(_form_cmp(df,_form(9))==1): raise ValueError("digit outside law")
    return True
def validate_program(steps):
    _run_stamp(); return _validate(steps)
def compile(steps):
    _run_stamp(); _validate(steps); return _h(steps)
def seal_program(steps):
    _run_stamp(); _validate(steps); return _h(steps)
def seal_matches(steps,seal):
    _run_stamp(); return _flag(_h(steps)==seal)
def quorum_gate(vals):
    _run_stamp()
    if _flag(_cmp(_count(vals),0)==0): return False
    return _flag(_cmp(_count_gated(vals),_count(vals))==0)
def quorum_count(vals):
    _run_stamp(); return _count_gated(vals)
def dose_balanced(granted,served,owed):
    _run_stamp(); return _flag(_form_cmp(_form_add(_form(served),_form(owed)),_form(granted))==0)
def dose_owed(granted,served):
    _run_stamp(); return _xsub(granted,served)
def gate_passes(r):
    _run_stamp(); return _gate(r)
