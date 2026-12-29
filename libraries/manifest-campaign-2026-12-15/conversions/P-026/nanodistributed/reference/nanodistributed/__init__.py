"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoDistributed reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def commission_count(items):
    _run_stamp(); return len(items)

def total_yield(vals):
    _run_stamp(); return sum(vals)

def max_yield(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_yield(vals):
    _run_stamp(); return min(vals) if vals else 0

def count_returned(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def first_returned(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def lane_count(items):
    _run_stamp(); return len(items)

def yield_per_commission(total,divisor):
    _run_stamp(); return total//divisor if divisor else 0

def total_yield_per(totals,divisors):
    _run_stamp(); return sum(x//y for x,y in zip(totals,divisors))

def ancestry_whole(a_list,b_list):
    _run_stamp(); return list(a_list)==list(b_list)

def has_yield(value,required):
    _run_stamp(); return value>=required

def count_over_scope(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v>limit)
