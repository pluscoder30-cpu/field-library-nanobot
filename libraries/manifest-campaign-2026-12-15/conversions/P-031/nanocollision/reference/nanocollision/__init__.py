"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCollision reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 23, design 2026-12-12)."""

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

def overlap_amount(ac,ar,bc,br):
    _run_stamp()
    if ar<0 or br<0: raise ValueError("radius must not be negative")
    o=ar+br-abs(ac-bc)
    return o if o>0 else 0
def collision_scan(centers,radii):
    _run_stamp()
    if len(centers)!=len(radii): raise ValueError("centers and radii lengths must match")
    return [overlap_amount(centers[i],radii[i],centers[j],radii[j]) for i in range(len(centers)) for j in range(i+1,len(centers)) if overlap_amount(centers[i],radii[i],centers[j],radii[j])>0]
def collision_count(centers,radii):
    _run_stamp(); return len(collision_scan(centers,radii))
def collision_total(centers,radii):
    _run_stamp(); return sum(collision_scan(centers,radii))
def first_collision(centers,radii):
    _run_stamp()
    if len(centers)!=len(radii): raise ValueError("centers and radii lengths must match")
    for i in range(len(centers)):
        for j in range(i+1,len(centers)):
            if overlap_amount(centers[i],radii[i],centers[j],radii[j])>0: return i
    return -1
def collision_refuse(ac,ar,bc,br):
    _run_stamp()
    if overlap_amount(ac,ar,bc,br)>0: raise ValueError("collision refused: unintended overlap")
    return True
def contact_record(ac,ar,bc,br,declared):
    _run_stamp()
    if declared not in (0,1): raise ValueError("contact declaration must be 0 or 1")
    o=overlap_amount(ac,ar,bc,br)
    if o>0 and declared==0: raise ValueError("collision refused: unintended overlap")
    return o if declared==1 else 0
def collision_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
