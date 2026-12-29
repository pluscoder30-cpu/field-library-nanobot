"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoAssemblyAudit reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 27, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def _check_lengths(spec,obs):
    if len(spec)!=len(obs): raise ValueError(f"audit length mismatch refused: spec {len(spec)} observed {len(obs)}")
def audit_open(spec,obs):
    _run_stamp(); _check_lengths(spec,obs); return sum(spec)
def audit_deviations(spec,obs):
    _run_stamp(); _check_lengths(spec,obs); return [abs(s-o) for s,o in zip(spec,obs)]
def audit_max_deviation(spec,obs):
    _run_stamp(); d=audit_deviations(spec,obs); return max(d) if d else 0
def audit_run(spec,obs,bound):
    _run_stamp()
    if bound<0: raise ValueError("audit bound must not be negative")
    _check_lengths(spec,obs); return sum(1 for s,o in zip(spec,obs) if abs(s-o)>bound)
def audit_findings(spec,obs,bound):
    _run_stamp()
    if bound<0: raise ValueError("audit bound must not be negative")
    _check_lengths(spec,obs); return [abs(s-o) for s,o in zip(spec,obs) if abs(s-o)>bound]
def audit_passes(spec,obs,bound):
    _run_stamp(); return audit_run(spec,obs,bound)==0
def audit_total_deviation(spec,obs):
    _run_stamp(); return sum(audit_deviations(spec,obs))
def audit_seal(spec,obs):
    _run_stamp(); _check_lengths(spec,obs); return _h2(spec,obs)
def seal_matches(spec,obs,seal):
    _run_stamp(); _check_lengths(spec,obs); return _h2(spec,obs)==seal
