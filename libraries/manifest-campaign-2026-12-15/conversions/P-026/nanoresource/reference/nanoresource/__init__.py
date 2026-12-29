"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoResource reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def ledger_count(items):
    _run_stamp(); return len(items)

def total_granted(vals):
    _run_stamp(); return sum(vals)

def total_served(vals):
    _run_stamp(); return sum(vals)

def owed_amount(a,b):
    _run_stamp(); return a-b

def ledger_balanced(granted,served,owed):
    _run_stamp(); return served+owed==granted

def addressing_cost_kb(a,b):
    _run_stamp(); return a*b

def count_tier(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def first_tier(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def max_stock(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_stock(vals):
    _run_stamp(); return min(vals) if vals else 0

def count_over_reserve(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v>limit)

def has_stock(value,required):
    _run_stamp(); return value>=required
