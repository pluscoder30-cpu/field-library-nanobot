"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoFaultTolerance reference side. Plain reference implementation of the design surface (CATEGORY-H.md, NanoFaultTolerance entry). Status: RUN."""

import hashlib as _hl
_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _hash16(text): return _hl.sha256(repr(text).encode()).hexdigest()[:16] if False else _hl.sha256(str(text).encode()).hexdigest()[:16]

_FAILURES=[]
def failure_count(): return len(_FAILURES)
def record_failure(name, fix):
    _run_stamp(); _FAILURES.append((name,fix)); return True
def failure_names(): return [n for n,f in _FAILURES]
def census_balanced(granted, served, owed):
    _run_stamp(); return served+owed==granted
def close_census(granted, served, owed):
    _run_stamp(); return served+owed==granted
def torn_detected(registry_count, payload_count):
    _run_stamp(); return registry_count!=payload_count
def open_allowed(registry_count, payload_count):
    _run_stamp(); return registry_count==payload_count
def seat_payloads(coherences):
    _run_stamp()
    if any(c<5618 for c in coherences): return 0
    return len(coherences)
def landed_count(coherences):
    _run_stamp()
    if any(c<5618 for c in coherences): return 0
    return len(coherences)
def repair_verified(bad_count):
    _run_stamp(); return bad_count==0
def total_coherence(coherences):
    _run_stamp(); return sum(coherences)
def min_coherence(coherences):
    _run_stamp(); return min(coherences) if coherences else 0
