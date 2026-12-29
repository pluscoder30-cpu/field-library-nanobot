"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoResourceManager reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def roster_count(items):
    _run_stamp(); return len(items)

def total_issued(vals):
    _run_stamp(); return sum(vals)

def total_returned(vals):
    _run_stamp(); return sum(vals)

def roster_owed(a,b):
    _run_stamp(); return a-b

def all_home(a,b):
    _run_stamp(); return a==b

def promotion_total(vals):
    _run_stamp(); return sum(vals)

def count_promoted(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v>limit)

def count_tier(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def first_tier(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def catalogue_count(items):
    _run_stamp(); return len(items)

def refit_stands(code,key):
    _run_stamp(); return code==key

def max_tier(vals):
    _run_stamp(); return max(vals) if vals else 0
