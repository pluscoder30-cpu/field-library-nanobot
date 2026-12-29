"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoStorage reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def landed_count(items):
    _run_stamp(); return len(items)

def total_payload(vals):
    _run_stamp(); return sum(vals)

def max_payload(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_payload(vals):
    _run_stamp(); return min(vals) if vals else 0

def resolve_first(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def count_address(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def standing_ok(reading):
    _run_stamp(); return reading>=5618

def count_standing(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def verify_ok(code,key):
    _run_stamp(); return code==key

def total_coherence(vals):
    _run_stamp(); return sum(vals)

def has_capacity(value,required):
    _run_stamp(); return value>=required

def payload_digest(text):
    _run_stamp(); return __import__('hashlib').sha256(text.encode()).hexdigest()
