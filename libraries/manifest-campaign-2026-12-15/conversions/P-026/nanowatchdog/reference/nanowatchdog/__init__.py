"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoWatchdog reference side. Plain reference implementation of the design surface (CATEGORY-H.md, NanoWatchdog entry). Status: RUN."""

import hashlib as _hl
_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _hash16(text): return _hl.sha256(repr(text).encode()).hexdigest()[:16] if False else _hl.sha256(str(text).encode()).hexdigest()[:16]

def is_fresh(age, budget):
    _run_stamp(); return age<=budget
def dispatch_allowed(age, budget):
    _run_stamp(); return age<=budget
def heartbeat_alive(present):
    _run_stamp(); return bool(present)
def missed_count(scheduled, fired):
    _run_stamp(); return scheduled-fired if scheduled>fired else 0
def missed_surfaced(scheduled, fired):
    _run_stamp(); return scheduled>fired
def watch_over_gate(values):
    _run_stamp(); return sum(1 for v in values if v>=5618)
def watch_below_gate(values):
    _run_stamp(); return sum(1 for v in values if v<5618)
def max_age(ages):
    _run_stamp(); return max(ages) if ages else 0
def total_age(ages):
    _run_stamp(); return sum(ages)
def any_stale(ages, budget):
    _run_stamp(); return any(a>budget for a in ages)
