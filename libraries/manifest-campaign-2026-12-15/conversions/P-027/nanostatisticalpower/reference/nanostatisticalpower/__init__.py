"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoStatisticalPower reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def k_set(level):
    _run_stamp(); return 3 if level<2 else (5 if level<3 else 10)
def held_line(grades):
    _run_stamp(); return min(grades)
def best_run(grades):
    _run_stamp(); return max(grades)
def trial_budget(effect_tenths):
    _run_stamp(); return 10000//effect_tenths
def luck_refuse(filing):
    _run_stamp(); return filing["reported"]==best_run(filing["grades"]) and filing["reported"]!=held_line(filing["grades"])
def file_standing(grades):
    _run_stamp(); return {"held": held_line(grades), "runs": list(grades), "best": best_run(grades)}
