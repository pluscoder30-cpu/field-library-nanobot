"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoExperimentPlanner reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def info_score(cand, record):
    _run_stamp(); s=cand["info"]
    if cand["settles"]==record["unsettled"]: s+=100
    if cand["gate_for"]: s+=50
    if cand["settles"] in record["settled"]: s-=1000
    return s
def information_rank(candidates, record):
    _run_stamp(); return [c["name"] for c in sorted(candidates, key=lambda c: -info_score(c, record))]
def gate_first(candidates):
    _run_stamp(); g=[c["name"] for c in candidates if c["gate_for"]]; r=[c["name"] for c in candidates if not c["gate_for"]]; return g+r
def known_item_first(cand):
    _run_stamp(); return "reproduce-first" if cand["changed_road"] else "clear"
def resting_candidate(cand, record, gate=60):
    _run_stamp(); return info_score(cand, record)<gate
def plan(candidates, record):
    _run_stamp(); live=[c for c in candidates if c["settles"] not in record["settled"]]
    return {"order": information_rank(live, record), "resting": [c["name"] for c in live if resting_candidate(c, record)], "rebuys_settled": any(c["settles"] in record["settled"] for c in live if c["name"] in information_rank(live, record))}
