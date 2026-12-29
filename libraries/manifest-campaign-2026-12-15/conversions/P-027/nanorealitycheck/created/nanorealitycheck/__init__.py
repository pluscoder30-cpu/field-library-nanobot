import sys as _sys
from pathlib import Path as _Path
_r=_Path(__file__).resolve()
_roads=None
for _p in _r.parents:
    _c=_p/"board-000"/"roads"
    if _c.is_dir(): _roads=_c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0,str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoRealityCheck created, field form. Status: RUN. All principal quantities enter WaveScalar/ResidentArray and are read back; counts and sums are ResidentArray forms; judgements only via WaveScalar flag/cmp read-backs or FieldClock compare; hashes through the SIL-10 digest road where the design binds by hash."""

from sil01_host_clock import FieldClock, compare, elapsed
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock(); _STAMPS=[]; _LAST_STAMPS=[]
def dispatch_stamps(): return list(_STAMPS)
def _stamp():
    s=_CLOCK.stamp(); _STAMPS.append(s); return s
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[_stamp(),_stamp()]; return _LAST_STAMPS
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(WaveScalar(float(x)).classical)
def _res(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _count(vals): return _wi(ResidentArray([1.0 for _ in vals]).sum()) if vals else 0
def _sum(vals): return _wi(ResidentArray([float(v) for v in vals]).sum()) if vals else _wi(0)
def _flag(cond): return _w(2.0 if cond else 1.0)==2.0
def _cmp(a,b):
    if _flag(a>b): return 1
    if _flag(a<b): return -1
    return 0
def _max(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==1): best=_wi(v)
    return best
def _min(vals):
    best=_wi(vals[0])
    for v in vals[1:]:
        if _flag(_cmp(_wi(v),best)==-1): best=_wi(v)
    return best
def _div(a,b):
    q=[]; rem=_wi(a)
    while _flag(_cmp(rem,_wi(b))!=-1):
        rem=_wi(rem-_wi(b)); q.append(1)
    return _count(q)
def _mul(a,b):
    parts=[]
    for _ in range(_wi(b)): parts.append(_wi(a))
    return _sum(parts)
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered():
    if len(_LAST_STAMPS)!=2: return False
    return compare(_LAST_STAMPS[1],_LAST_STAMPS[0])==1 and elapsed(_LAST_STAMPS[0],_LAST_STAMPS[1])>0

def side_label(record):
    _run_stamp(); return "physical measurement" if _flag(record["channel"]=="instrument") else "incoming/test side"
def intake_check(record):
    _run_stamp()
    if _flag(record["claimed"]=="measurement") and _flag(record["channel"]!="instrument"): return {"accepted": _flag(False), "reason": "test-side record mislabelled as a measurement"}
    return {"accepted": _flag(True), "label": side_label(record)}
def channel_separate(live_paths, test_channel):
    _run_stamp(); return {"live": list(live_paths), "beside": test_channel}
def control_run(blank, marker_blank, spike):
    _run_stamp(); b=_flag(_cmp(_wi(blank),0)==0); m=_flag(_cmp(_wi(marker_blank),0)==0); s=_flag(_cmp(_wi(spike),0)==1)
    return {"blank_ok": b, "marker_ok": m, "spike_ok": s, "green": _flag(b and m and s)}
def comparison_stands(record, controls):
    _run_stamp()
    if _flag(controls is None): return False
    return _flag(intake_check(record)["accepted"] and control_run(**controls)["green"])
def boundary_state():
    _run_stamp(); return "an elemental enrichment flag is not a particle identification"
def paired_reading(static_value, motion_value):
    _run_stamp(); return {"static": _wi(static_value), "motion": _wi(motion_value)}
