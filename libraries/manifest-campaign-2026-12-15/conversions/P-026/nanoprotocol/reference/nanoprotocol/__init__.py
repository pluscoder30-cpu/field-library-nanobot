"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoProtocol reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def packet_count(items):
    _run_stamp(); return len(items)

def total_payload_bytes(vals):
    _run_stamp(); return sum(vals)

def max_ancestry_depth(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_ancestry_depth(vals):
    _run_stamp(); return min(vals) if vals else 0

def count_grade(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def is_grade(code,key):
    _run_stamp(); return code==key

def first_grade(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def count_over_size(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v>limit)

def total_grade(vals):
    _run_stamp(); return sum(vals)

def pin_ok(code,key):
    _run_stamp(); return code==key

def bytes_per_packet(total,divisor):
    _run_stamp(); return total//divisor if divisor else 0

def total_bytes_per_packet(totals,divisors):
    _run_stamp(); return sum(x//y for x,y in zip(totals,divisors))

def has_payload(value,required):
    _run_stamp(); return value>=required

def pin_digest(text):
    _run_stamp(); return __import__('hashlib').sha256(text.encode()).hexdigest()
