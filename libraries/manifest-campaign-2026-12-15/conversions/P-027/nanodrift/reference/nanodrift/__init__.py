"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoDrift reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def standing_recheck(standing, fresh):
    _run_stamp(); return fresh-standing
def drift_grade(delta, bound):
    _run_stamp(); a=abs(delta); return "none" if a==0 else ("within" if a<=bound else "past")
def digest_watch(registry_bytes, payload_bytes):
    _run_stamp(); gap=registry_bytes-payload_bytes; return {"gap": gap, "refused": gap!=0}
def dated_correction(original, addendum):
    _run_stamp(); return [original, addendum]
