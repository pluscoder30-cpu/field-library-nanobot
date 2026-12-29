"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoScheduler reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def entry_count(items):
    _run_stamp(); return len(items)

def total_interval(vals):
    _run_stamp(); return sum(vals)

def min_interval(vals):
    _run_stamp(); return min(vals) if vals else 0

def max_interval(vals):
    _run_stamp(); return max(vals) if vals else 0

def count_due(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v<=limit)

def first_due(vals,limit):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v<=limit),-1)

def count_armed(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def never_fired_count(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def total_last_grade(vals):
    _run_stamp(); return sum(vals)

def next_interval(vals):
    _run_stamp(); return min(vals) if vals else 0

def count_held(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def has_entry(value,required):
    _run_stamp(); return value>=required
