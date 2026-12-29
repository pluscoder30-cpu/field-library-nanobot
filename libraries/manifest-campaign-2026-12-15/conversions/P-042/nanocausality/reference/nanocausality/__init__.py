"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCausality reference side. Plain reference implementation of the design surface (NANOCAUSALITY-DESIGN-2026-12-17.md, design 2026-12-17)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib, math
PHI=(1.0+math.sqrt(5.0))/2.0
GATE_MILLIONTHS=561800
RATIO_TOL=1e-6
FLOOR_READING=PHI**-2

REFUSALS=[]
def refused_links(): return [dict(r) for r in REFUSALS]

def _h_bytes(b): return hashlib.sha256(b).hexdigest()
def _link_byte_form(cause,effect,steps,divide,coherence):
    return repr([cause,effect,steps,divide,coherence])
def _link_seal(cause,effect,steps,divide,coherence):
    return _h_bytes(_link_byte_form(cause,effect,steps,divide,coherence).encode())
def _entry_byte_form(entry):
    if entry["kind"]=="link": return "link:"+entry["seal"]
    return "gap:"+entry["stage"]+":"+entry["code"]
def _chain_seal(entries):
    return _h_bytes(repr([_entry_byte_form(e) for e in entries]).encode())

def _counted_steps(ratio):
    lr=math.log(ratio)/math.log(PHI)
    if lr>=0: return int(math.floor(lr+0.5))
    return -int(math.floor(-lr+0.5))
def _ratio_check(cause,effect):
    ratio=effect/cause
    if ratio<=0: return None
    k=_counted_steps(ratio)
    target=PHI**k
    rel=abs(ratio-target)/target
    return ratio,k,rel

def _refuse(cause,effect,divide,reason):
    REFUSALS.append({"cause":cause,"effect":effect,"divide":divide,
                     "reason":reason,"grade":"RECORDED"})
    raise ValueError(reason)

def link_state(cause_reading,effect_reading,divide_name):
    _run_stamp()
    cause=float(cause_reading); effect=float(effect_reading)
    if cause==0.0 or effect==0.0:
        _refuse(cause,effect,divide_name,
                "zero does not exist: a position reading stands at the crossing")
    if cause==effect:
        _refuse(cause,effect,divide_name,
                "zero separation: no link stands at zero separation")
    checked=_ratio_check(cause,effect)
    if checked is None:
        _refuse(cause,effect,divide_name,
                "ratio does not read back at counted steps")
    ratio,k,rel=checked
    if k==0:
        _refuse(cause,effect,divide_name,
                "zero separation: no link stands at zero separation")
    if rel>RATIO_TOL:
        _refuse(cause,effect,divide_name,
                "ratio does not read back at counted steps")
    coherence=int(round(1000000*(1.0-rel)))
    if coherence<GATE_MILLIONTHS:
        _refuse(cause,effect,divide_name,
                "coherence below the 561800 gate")
    seal=_link_seal(cause,effect,k,divide_name,coherence)
    return {"kind":"link","cause":cause,"effect":effect,"steps":k,
            "ratio":ratio,"divide":divide_name,"coherence":coherence,
            "seal":seal,"grade":"SEALED","gaps_inherited":[]}

def _standing_effect(chain):
    pos=None
    for e in chain["entries"]:
        if e["kind"]=="link": pos=e["effect"]
    return pos
def _carried_gaps(chain):
    return [[e["stage"],e["code"]] for e in chain["entries"] if e["kind"]=="gap"]
def _new_chain(entries):
    return {"kind":"chain","entries":entries,"seal":_chain_seal(entries)}

def chain_extend(chain,link):
    _run_stamp()
    if link.get("kind")!="link":
        raise ValueError("only a stated link extends a chain")
    if chain is None:
        entry=dict(link); entry["gaps_inherited"]=[]
        return _new_chain([entry])
    pos=_standing_effect(chain)
    if pos is not None and link["cause"]!=pos:
        raise ValueError("link does not meet the standing effect-position")
    entry=dict(link); entry["gaps_inherited"]=_carried_gaps(chain)
    return _new_chain(list(chain["entries"])+[entry])

def gap_carry(chain,stage,code):
    _run_stamp()
    gap={"kind":"gap","floor":"phi^-2","floor_reading":FLOOR_READING,
         "stage":stage,"code":code,"grade":"CARRIED"}
    if chain is None: return _new_chain([gap])
    return _new_chain(list(chain["entries"])+[gap])

def chain_walk(chain):
    _run_stamp()
    entries=chain["entries"]
    gaps=[]
    lines=[]
    nlinks=0
    for i,e in enumerate(entries):
        if e["kind"]=="gap":
            gaps.append([e["stage"],e["code"]])
            lines.append({"index":i,"kind":"gap","stage":e["stage"],
                          "code":e["code"],"floor":e["floor"]})
            continue
        nlinks+=1
        seal=_link_seal(e["cause"],e["effect"],e["steps"],e["divide"],e["coherence"])
        if seal!=e["seal"]:
            raise ValueError(f"walk fails at link {i}: seal does not recompute")
        checked=_ratio_check(e["cause"],e["effect"])
        if checked is None:
            raise ValueError(f"walk fails at link {i}: ratio does not read back at its counted steps")
        ratio,k,rel=checked
        if k!=e["steps"] or ratio!=e["ratio"] or rel>RATIO_TOL:
            raise ValueError(f"walk fails at link {i}: ratio does not read back at its counted steps")
        if [list(g) for g in e.get("gaps_inherited",[])]!=gaps:
            raise ValueError(f"walk fails at link {i}: carried gap not inherited")
        lines.append({"index":i,"kind":"link","divide":e["divide"],
                      "steps":e["steps"],"seal_ok":True,
                      "gaps_inherited":[list(g) for g in gaps]})
    if _chain_seal(entries)!=chain["seal"]:
        raise ValueError("walk fails: chain seal does not recompute — an entry stands dropped or altered")
    return {"grade":"VERIFIED","links":nlinks,"gaps":gaps,"entries":lines}

def relation_report(chain):
    _run_stamp()
    links=[e for e in chain["entries"] if e["kind"]=="link"]
    gaps=_carried_gaps(chain)
    divides=",".join(e["divide"] for e in links)
    seals=[e["seal"] for e in links]
    return {"hypothesis_line":f"NanoHypothesis hypothesis-line: causal relation over {len(links)} link(s) [{divides}] enters as a hypothesis, not a finding",
            "claim_line":f"NanoEvidence claim-line: causal claim over {len(links)} link(s) with evidence line of {len(seals)} seal(s), graded as the evidence grades, not as a mechanism shown",
            "evidence_line":seals,"links":len(links),"gaps":gaps}
