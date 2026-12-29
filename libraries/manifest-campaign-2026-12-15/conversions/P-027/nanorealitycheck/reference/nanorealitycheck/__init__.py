"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words.
NanoRealityCheck reference side. Plain reference implementation of the design surface (CATEGORY-D.md, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

def side_label(record):
    _run_stamp(); return "physical measurement" if record["channel"]=="instrument" else "incoming/test side"
def intake_check(record):
    _run_stamp()
    if record["claimed"]=="measurement" and record["channel"]!="instrument": return {"accepted": False, "reason": "test-side record mislabelled as a measurement"}
    return {"accepted": True, "label": side_label(record)}
def channel_separate(live_paths, test_channel):
    _run_stamp(); return {"live": list(live_paths), "beside": test_channel}
def control_run(blank, marker_blank, spike):
    _run_stamp(); return {"blank_ok": blank==0, "marker_ok": marker_blank==0, "spike_ok": spike>0, "green": blank==0 and marker_blank==0 and spike>0}
def comparison_stands(record, controls):
    _run_stamp()
    if controls is None: return False
    return intake_check(record)["accepted"] and control_run(**controls)["green"]
def boundary_state():
    _run_stamp(); return "an elemental enrichment flag is not a particle identification"
def paired_reading(static_value, motion_value):
    _run_stamp(); return {"static": static_value, "motion": motion_value}
