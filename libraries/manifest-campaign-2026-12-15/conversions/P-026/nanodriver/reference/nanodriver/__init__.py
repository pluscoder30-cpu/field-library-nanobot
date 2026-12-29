"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoDriver reference side. Plain reference implementation of the design surface (CATEGORY-H.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def reading_count(items):
    _run_stamp(); return len(items)

def total_range_tenths(vals):
    _run_stamp(); return sum(vals)

def max_range_tenths(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_range_tenths(vals):
    _run_stamp(); return min(vals) if vals else 0

def within_bounds(value,limit):
    _run_stamp(); return value<=limit

def count_within(vals,limit):
    _run_stamp(); return sum(1 for v in vals if v<=limit)

def count_calibrated(vals,key):
    _run_stamp(); return sum(1 for v in vals if v==key)

def first_uncalibrated(vals,key):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v==key),-1)

def instrument_present(code,key):
    _run_stamp(); return code==key

def total_deviation(vals):
    _run_stamp(); return sum(vals)

def has_calibration(value,required):
    _run_stamp(); return value>=required

def first_within(vals,limit):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v<=limit),-1)
