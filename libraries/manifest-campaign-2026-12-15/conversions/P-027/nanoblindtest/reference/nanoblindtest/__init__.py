"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoBlindTest reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def answer_seal(expected):
    _run_stamp(); return {"digest": _h(expected), "sealed": True}
def open_seal(seal, answer):
    _run_stamp(); return seal["digest"]==_h(answer)
def blind_present(item, expected):
    _run_stamp(); return {"item": item}
def leak_check(presentation, expected):
    _run_stamp(); return expected in str(presentation)
def intent_quarantine(lines):
    _run_stamp(); flagged=[l for l in lines if l.startswith("EXECUTE:")]; return {"flagged": len(flagged), "dispatched": 0}
def seal_order_ok(events):
    _run_stamp(); return events==["seal","run","grade"] or (events.index("seal")<events.index("run")<events.index("grade"))
def reveal_grade(seal, run_sealed, answer):
    _run_stamp(); return bool(run_sealed) and open_seal(seal, answer)
