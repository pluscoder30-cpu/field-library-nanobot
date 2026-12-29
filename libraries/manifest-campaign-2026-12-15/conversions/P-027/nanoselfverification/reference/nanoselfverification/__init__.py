"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoSelfVerification reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def preflight(launch):
    _run_stamp()
    if not launch["tag_matches"]: return {"passed": False, "hop": "tag", "gap": "flat tag: tag does not name the road"}
    if launch["store_gap"]!=0: return {"passed": False, "hop": "store", "gap": launch["store_gap"]}
    if not launch["call_path_exists"]: return {"passed": False, "hop": "call-path", "gap": "declared call path not in driver"}
    return {"passed": True}
def control_pass(reproduced, standing):
    _run_stamp(); return list(reproduced)==list(standing)
def receipt_assert(run):
    _run_stamp(); st=run["stages"]; return all(st[i+1]>st[i] for i in range(len(st)-1))
def refusal_receipt(result):
    _run_stamp(); return {"hop": result.get("hop"), "gap": result.get("gap")}
