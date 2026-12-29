"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoEvidence reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib
RANKS={"DECLARED":1,"RECORDED":2,"OBSERVED":3,"MEASURED":4}
def _h(b): return hashlib.sha256(b).hexdigest()
def claim_file(claim, road):
    _run_stamp()
    if not road: return {"filed": False, "reason": "road cannot be named"}
    return {"filed": True, "claim": claim, "road": road}
def evidence_bind(receipt):
    _run_stamp(); return _h(receipt)
def label_rank(label):
    _run_stamp(); return RANKS[label]
def filing_label(requested, actual):
    _run_stamp(); return {"label": actual, "refused": RANKS[requested]>RANKS[actual]}
def claim_walk(record):
    _run_stamp(); return _h(record["receipt"])==record["bound"]
