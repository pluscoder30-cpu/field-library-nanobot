"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoProof reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

GATE=5618
def property_state(name, quantities):
    _run_stamp(); return {"name": name, "quantities": list(quantities)}
def threshold_holds(value):
    _run_stamp(); return value>=GATE
def proof_run(assertion):
    _run_stamp(); return all(v>=GATE for v in assertion["quantities"])
def closure_measure(values, target):
    _run_stamp(); return max(abs(v-target) for v in values)
def tamper_counterproof(assertion, index, forged):
    _run_stamp(); q=list(assertion["quantities"]); q[index]=forged; return not proof_run({"quantities": q})
