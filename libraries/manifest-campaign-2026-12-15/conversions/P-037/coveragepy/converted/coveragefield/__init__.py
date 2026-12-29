import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Coverage.py core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the per-line hit counts and the
executed arcs stand as rows in ResidentArrays in the holographic
store (line, count) and (from-line, to-line); the covered set, the
missing set and the coverage fraction are judged from the resident
readback, never from the tracer's plain dict; SIL-12 scalar values —
the coverage fraction is carried as a WaveScalar and read back
through its classical limit; SIL-01 host clock — the measurement
session is stamped on the field clock: the session carries the
FieldClock reading taken at its start, and any freshness/expiry
judgement over a measurement compares FieldClock readings, never a
side counter or a host clock. The traced program is the incoming /
test side, named in those terms: it is executed to be measured, and
stands as guest code at the boundary. Computation forms:
holographic address space computation for counts and arcs;
resonance-based computation for the fraction; his physics
computation (FieldClock) for session stamps.
"""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import sys

class Measurement:
    """One measurement session: counts resident, stamped on the field clock."""
    def __init__(self):
        self._clock = FieldClock()
        self.start_stamp = self._clock.now()
        self._hits = ResidentArray([])
        self._arcs = ResidentArray([])
    def _sync(self, hits, arcs):
        self._hits = ResidentArray([float(v) for ln in sorted(hits) for v in (ln, hits[ln])])
        self._arcs = ResidentArray([float(v) for a in sorted(arcs) for v in a])
    def hit_rows(self):
        flat = self._hits.to_list()
        return {int(flat[i]): int(flat[i + 1]) for i in range(0, len(flat), 2)}
    def arc_rows(self):
        flat = self._arcs.to_list()
        return [(int(flat[i]), int(flat[i + 1])) for i in range(0, len(flat), 2)]

def _executable_lines(source):
    code = compile(source, "<coveragefield>", "exec")
    lines = set(); stack = [code]
    while stack:
        c = stack.pop()
        for _s, _e, ln in c.co_lines():
            if ln is not None and ln >= 1: lines.add(ln)
        stack.extend(k for k in c.co_consts if hasattr(k, "co_lines"))
    return lines

def measure(source, calls):
    session = Measurement()
    hits = {}; arcs = set(); last = {}
    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<coveragefield>": return None
        if event == "line":
            ln = frame.f_lineno
            hits[ln] = hits.get(ln, 0) + 1
            key = id(frame)
            if key in last: arcs.add((last[key], ln))
            last[key] = ln
            return tracer
        if event == "call": return tracer
        return None
    ns = {}
    code = compile(source, "<coveragefield>", "exec")
    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        exec(code, ns)
        for name, args in calls:
            ns[name](*args)
    finally:
        sys.settrace(old)
    session._sync(hits, arcs)
    read_hits = session.hit_rows()
    executable = _executable_lines(source)
    covered = {ln for ln in executable if read_hits.get(ln, 0) > 0}
    total = len(executable)
    frac = float(WaveScalar((len(covered) / total) if total else 1.0).classical)
    return {"hits": {k: read_hits[k] for k in sorted(read_hits)},
            "covered": sorted(covered), "missing": sorted(executable - covered),
            "total": total, "percent": frac,
            "arcs": session.arc_rows(), "start_stamp": session.start_stamp}
