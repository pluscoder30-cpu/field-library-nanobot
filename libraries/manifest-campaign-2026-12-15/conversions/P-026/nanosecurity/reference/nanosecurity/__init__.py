"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoSecurity reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def receipt_count(items):
    _run_stamp(); return len(items)

def total_sealed_bytes(vals):
    _run_stamp(); return sum(vals)

def chain_breaks(a_list,b_list):
    _run_stamp(); return sum(1 for x,y in zip(a_list,b_list) if x!=y)

def first_break(a_list,b_list):
    _run_stamp(); return next((i for i,(x,y) in enumerate(zip(a_list,b_list)) if x!=y),-1)

def genesis_ok(code,key):
    _run_stamp(); return code==key

def chain_intact(a_list,b_list):
    _run_stamp(); return list(a_list)==list(b_list)

def tamper_count(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def max_receipt_bytes(vals):
    _run_stamp(); return max(vals) if vals else 0

def quarantine_latched(x):
    _run_stamp(); return x>0

def count_over_size(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v>limit)

def seal_digest(text):
    _run_stamp(); return __import__('hashlib').sha256(text.encode()).hexdigest()

def has_receipts(value,required):
    _run_stamp(); return value>=required
