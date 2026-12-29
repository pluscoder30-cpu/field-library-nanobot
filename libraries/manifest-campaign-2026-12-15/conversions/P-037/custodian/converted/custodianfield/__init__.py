import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""custodian core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the run log stands as rows in a
ResidentArray (job index, attempt, outcome-kind code, outcome-label
code) in the holographic store, re-synced on every event; the log
run_custodian returns is that resident store's readback, and each
job's final status is judged from the same readback, never from a
plain side list; SIL-12 scalar values — attempt and correction
counts are carried as WaveScalars at their judgements; SIL-04
thread/lock forms — each applied correction takes a field-clock
stamp through the FieldLock's clock, the stamp lands in a
ResidentArray (job index, stamp) in the holographic store, and the
returned correction counts are read back from that resident stamp
store. The jobs' own actions and the handlers' fixes are the
caller's code — guest contracts at the boundary, named, never
claimed converted; what converts is the management and
failure-handling judgement around them. Computation forms:
holographic address space computation for the run log and the
correction stamps; resonance-based computation for the counts.
"""
from sil04_thread_lock import FieldLock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar

_OK = 1.0; _ERR = 2.0

class CustodianError(Exception):
    def __init__(self, error):
        super().__init__(error); self.error = str(error)

class _RunLog:
    """Run-log rows resident (SIL-07): (job index, attempt, kind code,
    outcome-label code). Outcome labels stand in a label table indexed
    by the resident code, as symbol codes stand elsewhere in the
    campaign; every row's quantities ride the ResidentArray and the
    returned log is rebuilt from its readback."""
    def __init__(self, names):
        self._names = list(names); self._labels = []
        self._rows = []; self._store = ResidentArray([])
    def _label_code(self, text):
        if text not in self._labels: self._labels.append(text)
        return float(self._labels.index(text) + 1)
    def add(self, job_idx, attempt, kind, outcome):
        self._rows.append((float(job_idx), float(attempt), float(kind),
                           self._label_code(outcome)))
        self._store = ResidentArray([v for r in self._rows for v in r])
    def _flat(self): return self._store.to_list()
    def read(self):
        """The returned log: the resident store's readback."""
        flat = self._flat()
        return [(self._names[int(flat[i])], int(flat[i + 1]),
                 self._labels[int(flat[i + 3]) - 1])
                for i in range(0, len(flat), 4)]
    def kind_rows(self):
        flat = self._flat()
        return [(int(flat[i]), int(flat[i + 1]), int(flat[i + 2]))
                for i in range(0, len(flat), 4)]

class _StampStore:
    """Correction stamps resident (SIL-07): (job index, field stamp).

    Each stamp is a FieldClock reading taken through the FieldLock's
    clock at the moment a correction is applied; the stamps land in
    the holographic store and the correction counts are read back
    from this store."""
    def __init__(self): self._rows = []; self._store = ResidentArray([])
    def add(self, job_idx, stamp):
        self._rows.append((float(job_idx), float(stamp)))
        self._store = ResidentArray([v for r in self._rows for v in r])
    def read(self):
        flat = self._store.to_list()
        return [(int(flat[i]), flat[i + 1]) for i in range(0, len(flat), 2)]

def run_custodian(jobs, handlers, max_corrections=3):
    names = [j["name"] for j in jobs]
    log = _RunLog(names); stamps = _StampStore(); guard = FieldLock()
    status = {}; corrections = {}
    for ji, job in enumerate(jobs):
        corr = WaveScalar(0); attempt = 0
        while True:
            attempt += 1
            try:
                job["action"](job["state"])
                log.add(ji, attempt, _OK, "ok")
                status[job["name"]] = "completed"; break
            except CustodianError as e:
                log.add(ji, attempt, _ERR, "error:" + e.error)
                h = next((h for h in handlers if h["error"] == e.error), None)
                if h is None or int(corr.classical) >= max_corrections:
                    status[job["name"]] = "failed"; break
                # SIL-04: the correction's field stamp is seated in the
                # resident stamp store, where it is read back below.
                stamps.add(ji, guard._clock.now())
                h["fix"](job["state"]); corr = WaveScalar(int(corr.classical) + 1)
        corrections[job["name"]] = int(corr.classical)
    # Correction counts re-read from the resident stamp store: a job's
    # count is the number of its stamps standing in the readback.
    stamp_rows = stamps.read()
    for ji, name in enumerate(names):
        corrections[name] = int(WaveScalar(
            float(sum(1 for r in stamp_rows if r[0] == ji))).classical)
    # Status re-judged from the resident readback: a job stands
    # completed exactly when its last resident row is the OK code.
    rows = log.kind_rows()
    for ji, name in enumerate(names):
        mine = [r for r in rows if r[0] == ji]
        if mine:
            status[name] = "completed" if mine[-1][2] == int(_OK) else status[name]
    # The returned log is the resident store's readback (log.read()).
    return {"log": log.read(), "status": status, "corrections": corrections}
