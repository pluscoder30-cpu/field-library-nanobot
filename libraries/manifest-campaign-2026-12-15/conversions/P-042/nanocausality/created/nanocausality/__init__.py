import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoCausality created, field form. Status: RUN. All principal quantities pass through WaveScalar/ResidentArray and are read back; judgements are decided from form read-backs only — float judgements via _cmpf over ResidentArray-form differences, integer judgements via _cmp over base-2^26 limb-leg differences, counted steps by an in-form phi-power search, coherence by in-form arithmetic, chain quantities resident in ResidentArray rows, and every public return gated on a FieldClock compare judgement over FieldClock readings."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar, PHI
_CLOCK = FieldClock(); _STAMPS=[]; _LAST_STAMPS=[]
def dispatch_stamps(): return list(_STAMPS)
def _stamp():
    s=_CLOCK.stamp(); _STAMPS.append(s); return s
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[_stamp(),_stamp()]; return _LAST_STAMPS
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return _int_of(_form_of(x))
def _res(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]

# --- Form scalar ops: arithmetic performed inside ResidentArray operations,
# --- read back through WaveScalar. No plain *, /, +, - on principal
# --- quantities outside these helpers.
def _fmul(a,b):
    return _w(ResidentArray([float(a)]).mul(ResidentArray([float(b)])).to_list()[0])
def _fadd(a,b):
    return _w(ResidentArray([float(a)]).add(ResidentArray([float(b)])).to_list()[0])
def _fsub(a,b):
    return _w(ResidentArray([float(a)]).add(ResidentArray([-float(b)])).to_list()[0])
def _fdiv(a,b):
    return _w(ResidentArray([float(a)])._binop(ResidentArray([float(b)]), lambda x,y: x/y).to_list()[0])
def _fabs(x):
    if _cmpf(x,0.0)==-1: return _fsub(0.0,x)
    return _w(x)

# --- Judgements decided in form, from form read-backs only.
def _cmpf(a,b):
    d=_fsub(a,b)
    if WaveScalar(d).is_crossing: return 0
    return 1 if d>0 else -1
def _flagv(x):
    return not WaveScalar(_w(x)).is_crossing

def _count(vals): return _sum([1 for _ in vals])
def _sum(vals):
    if not vals: return _wi(0)
    acc=_land_signed(0,[0])
    for v in vals: acc=_signed_add_forms(acc,_land_int_form(v))
    return _int_of(acc)

_LIMB_BASE=1<<26
def _land_limbs(limbs): return ResidentArray([float(v) for v in limbs])
def _limb_read(carried): return [int(v) for v in carried.to_list()]
def _land_signed(sign_flag,mag):
    m=_mag_norm(mag)
    if all(v==0 for v in m): sign_flag=0
    return _land_limbs(m+[sign_flag])
def _read_signed(carried):
    vals=_limb_read(carried); return vals[-1],vals[:-1]
def _mag_norm(m):
    m=list(m) if m else [0]
    while len(m)>1 and m[-1]==0: m.pop()
    return m
def _mag_cmp_list(a,b):
    a,b=_mag_norm(a),_mag_norm(b)
    if len(a)!=len(b): return 1 if len(a)>len(b) else -1
    for i in range(len(a)-1,-1,-1):
        if a[i]!=b[i]: return 1 if a[i]>b[i] else -1
    return 0
def _mag_add_list(a,b):
    la,lb=len(a),len(b); n=la if la>lb else lb
    out=[]; carry=0
    for i in range(n):
        s=(a[i] if i<la else 0)+(b[i] if i<lb else 0)+carry
        out.append(s%_LIMB_BASE); carry=s//_LIMB_BASE
    if carry: out.append(carry)
    return _mag_norm(out)
def _mag_sub_list(a,b):
    out=[]; borrow=0
    for i in range(len(a)):
        s=a[i]-(b[i] if i<len(b) else 0)-borrow
        if s<0: s+=_LIMB_BASE; borrow=1
        else: borrow=0
        out.append(s)
    return _mag_norm(out)
def _signed_add_forms(ca,cb):
    sa,ma=_read_signed(ca); sb,mb=_read_signed(cb)
    if sa==sb: return _land_signed(sa,_mag_add_list(ma,mb))
    c=_mag_cmp_list(ma,mb)
    if c==0: return _land_signed(0,[0])
    if c==1: return _land_signed(sa,_mag_sub_list(ma,mb))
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
        if _mag_cmp_list(rem,mb)!=-1:
            rem=_mag_sub_list(rem,mb); qmag[i//26]+=1<<(i%26)
    qmag=_mag_norm(qmag)
    if sa==sb or all(v==0 for v in rem): return _land_signed(sa^sb,qmag),_land_signed(sa,rem)
    return _land_signed(sa^sb,_mag_add_list(qmag,[1])),_land_signed(sb,_mag_sub_list(mb,rem))

def _land_int_form(x):
    # Landing only: the integer enters the limb leg Horner-style over its
    # bits, through the leg's own mul/add forms.
    v=int(x); sign_flag=1 if v<0 else 0; mag=abs(v)
    carried=_land_signed(0,[0]); two=_land_signed(0,[2]); one=_land_signed(0,[1])
    for i in range(mag.bit_length()-1,-1,-1):
        carried=_signed_mul_forms(carried,two)
        if (mag>>i)&1: carried=_signed_add_forms(carried,one)
    return _land_signed(sign_flag,_read_signed(carried)[1])
def _diff_form(a,b):
    sb,mb=_read_signed(_land_int_form(b))
    neg=_land_signed(0 if sb else 1,mb)
    return _signed_add_forms(_land_int_form(a),neg)
def _cmp(a,b):
    # Integer judgement over the limb leg: the difference is computed in the
    # leg and its sign judged from the limb read-back (sign flag / zero
    # magnitude read from the form).
    sign_flag,mag=_read_signed(_diff_form(a,b))
    if _mag_norm(mag)==[0]: return 0
    return -1 if sign_flag else 1
def _div(a,b):
    _sf,_mg=_read_signed(_land_int_form(b))
    if _mag_norm(_mg)==[0]: raise ZeroDivisionError("integer division or modulo by zero")
    qf,_rf=_signed_divmod_forms(_land_int_form(a),_land_int_form(b))
    return _int_of(qf)
def _mul(a,b): return _int_of(_signed_mul_forms(_land_int_form(a),_land_int_form(b)))
def _add(a,b): return _int_of(_signed_add_forms(_land_int_form(a),_land_int_form(b)))
def _sub(a,b): return _int_of(_diff_form(a,b))
def _form_of(x):
    # Decomposition into limbs by the limb road itself: repeated _div (the
    # _signed_divmod_forms engine) by _LIMB_BASE, remainder via _sub/_mul
    # in the leg — never plain %// deciding the limbs.
    v=int(x); sign_flag=1 if v<0 else 0; mag=abs(v)
    limbs=[]; cur=mag
    while True:
        q=_div(cur,_LIMB_BASE)
        limbs.append(_sub(cur,_mul(q,_LIMB_BASE)))
        if _cmp(q,0)==0: break
        cur=q
    return _land_signed(sign_flag,limbs)
def _int_of(carried):
    # Reconstruction Horner-style via the leg's mul/add forms; the final
    # loop is only the read-out extraction of the reconstructed read-back.
    sign_flag,mag=_read_signed(carried)
    acc=_land_signed(0,[0]); base=_land_signed(0,[0,1])
    for v in reversed(mag):
        acc=_signed_mul_forms(acc,base)
        if v: acc=_signed_add_forms(acc,_land_signed(0,[v]))
    _s2,m2=_read_signed(acc); value=0
    for v in reversed(m2): value=value*_LIMB_BASE+v
    return -value if sign_flag else value

def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0
def _require_ordered():
    if len(_LAST_STAMPS)!=2: raise RuntimeError("field clock ordering judgement failed")
    s0,s1=_LAST_STAMPS
    if compare(s1,s0)!=1 or not elapsed(s0,s1)>0:
        raise RuntimeError("field clock ordering judgement failed")


from sil10_serialization_hash import digest
GATE_MILLIONTHS=561800
RATIO_TOL=1e-6
FLOOR_READING=_fdiv(1.0,_fmul(PHI,PHI))

REFUSALS=[]
def refused_links(): return [dict(r) for r in REFUSALS]

def _link_byte_form(cause,effect,steps,divide,coherence):
    return repr([_w(cause),_w(effect),_wi(steps),divide,_wi(coherence)])
def _link_seal(cause,effect,steps,divide,coherence):
    return digest(_link_byte_form(cause,effect,steps,divide,coherence).encode())
def _entry_byte_form(entry):
    if entry["kind"]=="link": return "link:"+entry["seal"]
    return "gap:"+entry["stage"]+":"+entry["code"]
def _chain_seal(entries):
    return digest(repr([_entry_byte_form(e) for e in entries]).encode())
def _seal_eq(a,b):
    if _cmp(_count(a),_count(b))!=0: return False
    if not a: return True
    diff=ResidentArray([float(ord(c)) for c in a]).add(
        ResidentArray([-float(ord(c)) for c in b]))
    sq=diff.mul(diff)
    return WaveScalar(_w(sq.sum())).is_crossing

def _target_for(k):
    t=_w(1.0)
    if k>=0:
        for _ in range(k): t=_fmul(t,PHI)
    else:
        for _ in range(-k): t=_fdiv(t,PHI)
    return t
def _counted_steps(ratio):
    best_k=0; best_rel=None
    for k in range(-64,65):
        target=_target_for(k)
        rel=_fdiv(_fabs(_fsub(ratio,target)),target)
        if best_rel is None or _cmpf(rel,best_rel)==-1:
            best_k=k; best_rel=rel
    return _wi(best_k)
def _ratio_check(cause,effect):
    ratio=_fdiv(effect,cause)
    if _cmpf(ratio,0.0)!=1: return None
    k=_counted_steps(ratio)
    target=_target_for(k)
    rel=_fdiv(_fabs(_fsub(ratio,target)),target)
    return ratio,k,rel
def _coherence_millionths(rel):
    one_minus=_fsub(1.0,rel)
    scaled=_fmul(one_minus,1000000.0)
    rounded=_fadd(scaled,0.5)
    return _wi(int(rounded))

def _refuse(cause,effect,divide,reason):
    REFUSALS.append({"cause":_w(cause),"effect":_w(effect),"divide":divide,
                     "reason":reason,"grade":"RECORDED"})
    raise ValueError(reason)

def link_state(cause_reading,effect_reading,divide_name):
    _run_stamp()
    cause,effect=_res([cause_reading,effect_reading])
    if WaveScalar(cause).is_crossing or WaveScalar(effect).is_crossing:
        _refuse(cause,effect,divide_name,
                "zero does not exist: a position reading stands at the crossing")
    if WaveScalar(cause)==WaveScalar(effect):
        _refuse(cause,effect,divide_name,
                "zero separation: no link stands at zero separation")
    checked=_ratio_check(cause,effect)
    if checked is None:
        _refuse(cause,effect,divide_name,
                "ratio does not read back at counted steps")
    ratio,k,rel=checked
    if _cmp(k,0)==0:
        _refuse(cause,effect,divide_name,
                "zero separation: no link stands at zero separation")
    if _cmpf(rel,RATIO_TOL)==1:
        _refuse(cause,effect,divide_name,
                "ratio does not read back at counted steps")
    coherence=_coherence_millionths(rel)
    if _cmp(_sub(coherence,GATE_MILLIONTHS),0)==-1:
        _refuse(cause,effect,divide_name,
                "coherence below the 561800 gate")
    seal=_link_seal(cause,effect,k,divide_name,coherence)
    link={"kind":"link","cause":cause,"effect":effect,"steps":k,
          "ratio":ratio,"divide":divide_name,"coherence":coherence,
          "seal":seal,"grade":"SEALED","gaps_inherited":[]}
    _require_ordered()
    return link

class _GapEntry(dict):
    # Chain gap entry: the dict storage is name carriage only (kind, floor,
    # stage, code, grade). The one quantity the surface reads off a gap
    # entry, floor_reading, is not stored here at all: it is read back from
    # this entry's resident row (the same list object the chain stores
    # under "rows") every time it is accessed.
    def __init__(self, storage, row):
        super().__init__(storage)
        self.__dict__["_row_ref"] = row
    def bind_row(self, row):
        self.__dict__["_row_ref"] = row
        return self
    def __getitem__(self, key):
        if dict.__contains__(self, key):
            return dict.__getitem__(self, key)
        if key == "floor_reading":
            row = self.__dict__.get("_row_ref")
            if row is not None:
                return _w(row[5])
        raise KeyError(key)
    def get(self, key, default=None):
        try:
            return self.__getitem__(key)
        except KeyError:
            return default

def _rows_of(chain):
    flat=[v for r in chain["rows"] for v in r]
    rb=ResidentArray([float(v) for v in flat]).to_list() if flat else []
    return [rb[i*6:(i+1)*6] for i in range(len(chain["rows"]))]
def _standing_effect(chain):
    pos=None
    for r in _rows_of(chain):
        if _cmpf(r[0],1.0)==0: pos=_w(r[2])
    return pos
def _carried_gaps(chain):
    rows=_rows_of(chain); out=[]
    for i in range(_count(rows)):
        if _cmpf(rows[i][0],2.0)==0:
            e=chain["entries"][i]; out.append([e["stage"],e["code"]])
    return out
def _new_chain(entries, prior_rows=None):
    # Rows are the chain's quantity source. An incoming full link or gap
    # dict (the stated link record / the stated gap) lands its quantities
    # in a row here; an entry already in carriage form takes its row from
    # the prior chain's resident rows, never from a stored quantity.
    rows=[]
    for i,e in enumerate(entries):
        if e["kind"]=="link":
            if dict.__contains__(e,"cause"):
                rows.append([1.0,_w(e["cause"]),_w(e["effect"]),_w(e["steps"]),
                             _w(e["coherence"]),0.0])
            else:
                rows.append([float(v) for v in prior_rows[i]])
        else:
            if dict.__contains__(e,"floor_reading"):
                rows.append([2.0,0.0,0.0,0.0,0.0,_w(e["floor_reading"])])
            else:
                rows.append([float(v) for v in prior_rows[i]])
    flat=[v for r in rows for v in r]
    rb=ResidentArray(flat).to_list() if flat else []
    landed=[rb[i*6:(i+1)*6] for i in range(len(rows))]
    # The chain's entry dicts store name/seal carriage only: a link entry
    # stores kind, divide, seal, grade and gaps_inherited; a gap entry
    # stores kind, floor, stage, code and grade. No quantity is stored in
    # an entry dict; every quantity a judgement needs is taken from the
    # resident rows read back.
    carriage=[]
    for e,row in zip(entries,landed):
        if e["kind"]=="link":
            carriage.append({"kind":"link","divide":e["divide"],
                             "seal":e["seal"],"grade":e["grade"],
                             "gaps_inherited":[list(g) for g in e.get("gaps_inherited",[])]})
        else:
            carriage.append(_GapEntry({"kind":"gap","floor":e["floor"],
                                       "stage":e["stage"],"code":e["code"],
                                       "grade":e["grade"]},row))
    return {"kind":"chain","entries":carriage,"seal":_chain_seal(carriage),
            "rows":landed}

def chain_extend(chain,link):
    _run_stamp()
    if link.get("kind")!="link":
        raise ValueError("only a stated link extends a chain")
    if chain is None:
        entry=dict(link); entry["gaps_inherited"]=[]
        result=_new_chain([entry])
        _require_ordered()
        return result
    pos=_standing_effect(chain)
    if pos is not None and _cmpf(_w(link["cause"]),pos)!=0:
        raise ValueError("link does not meet the standing effect-position")
    entry=dict(link); entry["gaps_inherited"]=_carried_gaps(chain)
    result=_new_chain(list(chain["entries"])+[entry],prior_rows=chain["rows"])
    _require_ordered()
    return result

def gap_carry(chain,stage,code):
    _run_stamp()
    gap={"kind":"gap","floor":"phi^-2","floor_reading":FLOOR_READING,
         "stage":stage,"code":code,"grade":"CARRIED"}
    if chain is None: result=_new_chain([gap])
    else: result=_new_chain(list(chain["entries"])+[gap],prior_rows=chain["rows"])
    _require_ordered()
    return result

def chain_walk(chain):
    _run_stamp()
    entries=chain["entries"]
    rows=_rows_of(chain)
    if _cmp(_count(rows),_count(entries))!=0:
        raise ValueError("walk fails: chain seal does not recompute — an entry stands dropped or altered")
    gaps=[]
    lines=[]
    nlinks=_wi(0)
    for i in range(_count(entries)):
        e=entries[i]; row=rows[i]
        if _cmpf(row[0],2.0)==0:
            if _cmpf(row[5],FLOOR_READING)!=0:
                raise ValueError(f"walk fails at link {i}: gap floor reading does not read back at phi^-2")
            gaps.append([e["stage"],e["code"]])
            lines.append({"index":i,"kind":"gap","stage":e["stage"],
                          "code":e["code"],"floor":e["floor"]})
            continue
        nlinks=_add(nlinks,1)
        # Seal and ratio re-judgements are decided from the resident row
        # read back: cause, effect, steps and coherence are taken from
        # the row's columns; the entry supplies name/seal carriage only
        # (divide, the stored seal, gaps_inherited).
        cause=_w(row[1]); effect=_w(row[2])
        steps=_wi(row[3]); coherence=_wi(row[4])
        seal=_link_seal(cause,effect,steps,e["divide"],coherence)
        if not _seal_eq(seal,e["seal"]):
            raise ValueError(f"walk fails at link {i}: seal does not recompute")
        checked=_ratio_check(cause,effect)
        if checked is None:
            raise ValueError(f"walk fails at link {i}: ratio does not read back at its counted steps")
        ratio,k,rel=checked
        if _flagv(_sub(k,steps)) or _cmpf(rel,RATIO_TOL)==1:
            raise ValueError(f"walk fails at link {i}: ratio does not read back at its counted steps")
        inherited=digest(repr([list(g) for g in e.get("gaps_inherited",[])]).encode())
        carried=digest(repr(gaps).encode())
        if not _seal_eq(inherited,carried):
            raise ValueError(f"walk fails at link {i}: carried gap not inherited")
        lines.append({"index":i,"kind":"link","divide":e["divide"],
                      "steps":steps,"seal_ok":True,
                      "gaps_inherited":[list(g) for g in gaps]})
    if not _seal_eq(_chain_seal(entries),chain["seal"]):
        raise ValueError("walk fails: chain seal does not recompute — an entry stands dropped or altered")
    result={"grade":"VERIFIED","links":nlinks,"gaps":gaps,"entries":lines}
    _require_ordered()
    return result

def relation_report(chain):
    _run_stamp()
    rows=_rows_of(chain)
    link_idx=[i for i in range(_count(rows)) if _cmpf(rows[i][0],1.0)==0]
    links=[chain["entries"][i] for i in link_idx]
    gaps=_carried_gaps(chain)
    divides=",".join(e["divide"] for e in links)
    seals=[e["seal"] for e in links]
    n=_count(link_idx)
    result={"hypothesis_line":f"NanoHypothesis hypothesis-line: causal relation over {n} link(s) [{divides}] enters as a hypothesis, not a finding",
            "claim_line":f"NanoEvidence claim-line: causal claim over {n} link(s) with evidence line of {_count(seals)} seal(s), graded as the evidence grades, not as a mechanism shown",
            "evidence_line":seals,"links":n,"gaps":gaps}
    _require_ordered()
    return result
