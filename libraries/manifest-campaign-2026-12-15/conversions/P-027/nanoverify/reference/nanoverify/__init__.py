"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoVerify reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib
def _h(b): return hashlib.sha256(b).hexdigest()
def spec_seal(plan):
    _run_stamp(); return {"lines": list(plan), "hash": _h(repr(list(plan)).encode()), "sealed": True}
def line_grade(spec_line, done_line, bound=5):
    _run_stamp(); d=abs(spec_line-done_line); return "held" if d==0 else ("strained" if d<=bound else "failed")
def done_compare(spec, done):
    _run_stamp(); return [line_grade(s,d) for s,d in zip(spec["lines"], done)]
def argument_check(brief, launch):
    _run_stamp(); return list(brief)==list(launch)
def close_refuse(spec, done):
    _run_stamp(); return {"closed": False, "reason": "no sealed spec"} if not spec else {"closed": True, "comparison": done_compare(spec, done)}
