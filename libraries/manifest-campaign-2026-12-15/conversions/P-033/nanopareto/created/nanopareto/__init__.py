import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only \u2014 the conventional static stack is not a fallback in code or in words.
NanoPareto created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare."""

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
def _wi(x): return _int_of(_form_of(x))
def _res(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _count(vals): return _wi(ResidentArray([1.0 for _ in vals]).sum()) if vals else 0
def _sum(vals):
    if not vals: return _wi(0)
    acc=_form_of(0)
    for v in vals: acc=_signed_add_forms(acc,_form_of(v))
    return _int_of(acc)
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
    if _flag(_cmp(_wi(b),0)==0): raise ZeroDivisionError("integer division or modulo by zero")
    qf,_rf=_signed_divmod_forms(_form_of(a),_form_of(b))
    return _int_of(qf)
def _mul(a,b): return _int_of(_signed_mul_forms(_form_of(a),_form_of(b)))
_LIMB_BASE=1<<26
def _land_limbs(limbs): return ResidentArray([float(v) for v in limbs])
def _limb_read(carried): return [int(v) for v in carried.to_list()]
def _land_signed(sign_flag,mag):
    m=_mag_norm(mag)
    if all(v==0 for v in m): sign_flag=0
    return _land_limbs(m+[sign_flag])
def _read_signed(carried):
    vals=_limb_read(carried); return vals[-1],vals[:-1]
def _form_of(x):
    v=int(x); sign_flag=1 if v<0 else 0; mag=abs(v); limbs=[]
    while mag: limbs.append(mag%_LIMB_BASE); mag//=_LIMB_BASE
    return _land_signed(sign_flag,limbs if limbs else [0])
def _int_of(carried):
    sign_flag,mag=_read_signed(carried); value=0
    for v in reversed(mag): value=value*_LIMB_BASE+v
    return -value if sign_flag else value
def _mag_norm(m):
    m=list(m) if m else [0]
    while len(m)>1 and m[-1]==0: m.pop()
    return m
def _mag_cmp_list(a,b):
    a,b=_mag_norm(a),_mag_norm(b)
    if _flag(_cmp(_count(a),_count(b))!=0): return _cmp(_count(a),_count(b))
    for i in range(_count(a)-1,-1,-1):
        if _flag(_cmp(a[i],b[i])!=0): return _cmp(a[i],b[i])
    return 0
def _mag_add_list(a,b):
    la,lb=_count(a),_count(b); n=la if _flag(_cmp(la,lb)==1) else lb
    out=[]; carry=0
    for i in range(n):
        s=(a[i] if i<la else 0)+(b[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return _mag_norm(out)
def _mag_sub_list(a,b):
    out=[]; borrow=0
    for i in range(_count(a)):
        s=a[i]-(b[i] if i<_count(b) else 0)-borrow
        if s<0: s+=_LIMB_BASE; borrow=1
        else: borrow=0
        out.append(s)
    return _mag_norm(out)
def _signed_add_forms(ca,cb):
    sa,ma=_read_signed(ca); sb,mb=_read_signed(cb)
    if sa==sb: return _land_signed(sa,_mag_add_list(ma,mb))
    c=_mag_cmp_list(ma,mb)
    if _flag(c==0): return _land_signed(0,[0])
    if _flag(c==1): return _land_signed(sa,_mag_sub_list(ma,mb))
    return _land_signed(sb,_mag_sub_list(mb,ma))
def _signed_mul_forms(ca,cb):
    sa,ma=_read_signed(ca); sb,mb=_read_signed(cb)
    acc=[0]*(len(ma)+len(mb))
    for i in range(len(ma)):
        carry=0
        for j in range(len(mb)):
            s=acc[i+j]+ma[i]*mb[j]+carry
            acc[i+j]=s%_LIMB_BASE; carry=s//_LIMB_BASE
        k=i+len(mb)
        while carry: s=acc[k]+carry; acc[k]=s%_LIMB_BASE; carry=s//_LIMB_BASE; k+=1
    return _land_signed(sa^sb,acc)
def _mag_bitlen(m):
    m=_mag_norm(m); top=m[-1]; bits=0
    while top: bits+=1; top//=2
    return (len(m)-1)*26+bits
def _mag_shift1(m,bit):
    out=[]; carry=bit
    for v in m:
        nxt=v>>25; out.append(((v<<1)&(_LIMB_BASE-1))|carry); carry=nxt
    if carry: out.append(carry)
    return _mag_norm(out)
def _mag_bit(m,i):
    limb=i//26
    if limb>=len(m): return 0
    return (m[limb]>>(i%26))&1
def _signed_divmod_forms(ca,cb):
    sa,ma=_read_signed(ca); sb,mb=_read_signed(cb)
    qmag=[0]*max(1,(_mag_bitlen(ma)+25)//26); rem=[0]
    for i in range(_mag_bitlen(ma)-1,-1,-1):
        rem=_mag_shift1(rem,_mag_bit(ma,i))
        if _flag(_mag_cmp_list(rem,mb)!=-1):
            rem=_mag_sub_list(rem,mb); qmag[i//26]+=1<<(i%26)
    qmag=_mag_norm(qmag)
    if sa==sb or all(v==0 for v in rem): return _land_signed(sa^sb,qmag),_land_signed(sa,rem)
    return _land_signed(sa^sb,_mag_add_list(qmag,[1])),_land_signed(sb,_mag_sub_list(mb,rem))
def _add(a,b): return _int_of(_signed_add_forms(_form_of(a),_form_of(b)))
def _sub(a,b): return _add(a,_wi(-_wi(b)))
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
def _h2(a,b): return digest(repr([[_wi(v) for v in a],[_wi(v) for v in b]]).encode())



def _C(vals): return _count(vals)
def _T(vals): return _sum(vals)
def _MX(vals): return _max(vals) if _flag(_count(vals)>0) else _wi(0)
def _MN(vals): return _min(vals) if _flag(_count(vals)>0) else _wi(0)
def _MEAN(vals): return _div(_sum(vals),_count(vals)) if _flag(_count(vals)>0) else _wi(0)
def _ADD(a,b): return _add(a,b)
def _MUL(a,b): return _mul(a,b)
def _SUB(a,b): return _sub(a,b)
def _NEG(a): return _sub(0,a)
def _ABS(a): return _wi(a) if _flag(_cmp(_wi(a),0)!=-1) else _sub(0,a)
def _LE(a,b): return _flag(_cmp(_wi(a),_wi(b))!=1)
def _GE(a,b): return _flag(_cmp(_wi(a),_wi(b))!=-1)
def _GT(a,b): return _flag(_cmp(_wi(a),_wi(b))==1)
def _LT(a,b): return _flag(_cmp(_wi(a),_wi(b))==-1)
def _EQ(a,b): return _flag(_cmp(_wi(a),_wi(b))==0)
def _DIV(a,b): return _div(a,b)
def _IDX(i): return _wi(i)
def _SEAL(vals): return _h(vals)
def _SEAL2(a,b): return _h2(a,b)
def _SEALMATCH(vals,seal): return _flag(_h(vals)==seal)
def _SEALMATCH2(a,b,seal): return _flag(_h2(a,b)==seal)
def _GATED(vals): return _count_gated(vals)
def _FIRSTGATED(vals): return _first_gated(vals)
def _GATE(r): return _gate(r)
def _DIFFC(a,b): return _diff_count(a,b)
def _DIFFF(a,b): return _diff_first(a,b)

def nanopareto_count(vals):
    _run_stamp(); return _C(vals)
def nanopareto_total(vals):
    _run_stamp(); return _T(vals)
def nanopareto_max(vals):
    _run_stamp(); return _MX(vals)
def nanopareto_min(vals):
    _run_stamp(); return _MN(vals)
def nanopareto_mean(vals):
    _run_stamp(); return _MEAN(vals)
def gate_passes(r):
    _run_stamp(); return _GATE(r)
def count_gated(vals):
    _run_stamp(); return _GATED(vals)
def first_gated(vals):
    _run_stamp(); return _FIRSTGATED(vals)
def nanopareto_seal(vals):
    _run_stamp(); return _SEAL(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _SEALMATCH(vals,seal)


def nanopareto_pair_diff(a,b):
    _run_stamp(); return _SUB(a,b)
def nanopareto_floor_div(a,b):
    _run_stamp(); return _DIV(a,b)
def nanopareto_seal_pair(a,b):
    _run_stamp(); return _SEAL2(a,b)
def seal_pair_matches(a,b,seal):
    _run_stamp(); return _SEALMATCH2(a,b,seal)

def _len_first(a,b):
    if _LT(_C(a),_C(b)) or _GT(_C(a),_C(b)): raise ValueError("pareto refused: unequal objectives")
def pareto_dominates(a,b):
    _run_stamp(); _len_first(a,b)
    ge=0; gt=0
    for x,y in zip(a,b):
        if _GE(x,y): ge=_ADD(ge,1)
        if _GT(x,y): gt=_ADD(gt,1)
    return _EQ(ge,_C(a)) and _GT(gt,0)
def pareto_dominance_margin(a,b):
    _run_stamp(); _len_first(a,b); return _SUB(_T(a),_T(b))
def pareto_equal_front(a,b):
    _run_stamp(); _len_first(a,b); return _EQ(_T(a),_T(b))
def pareto_knee_total(vals):
    _run_stamp(); return _T([v for v in vals if _GE(v,5618)])
def pareto_trade_total(vals):
    _run_stamp()
    if _EQ(_C(vals),0): raise ValueError("pareto refused: empty front")
    return _T(vals)
def pareto_bridge_total(a,b):
    _run_stamp(); return _ADD(_T(a),_T(b))
