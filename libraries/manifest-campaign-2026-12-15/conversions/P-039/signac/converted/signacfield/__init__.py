import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p / "board-000" / "roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

from sil10_serialization_hash import deterministic_bytes, digest as _dig
def _seat_value(v):
    """Seat a state-point value in the form and return the read-back:
    numerics through WaveScalar, strings through their resident
    code form, booleans as resident flags."""
    if isinstance(v, bool): return _w(_res([1.0 if v else -1.0])[0]) > 0.0
    if isinstance(v, (int, float)): return _w(v) if isinstance(v, float) else _wi(v)
    if isinstance(v, str):
        rb = _res([float(ord(c)) for c in v]); return "".join(chr(_wi(c)) for c in rb)
    return v
def _canon(sp):
    return {k: _seat_value(sp[k]) for k in sorted(sp.keys())}
def job_id(sp):
    """The job identity is the SIL-10 digest re-derived over the
    deterministic bytes of the canonical state point built from
    read-backs alone."""
    return _dig(deterministic_bytes(_canon(sp)))
class Job:
    def __init__(self, project, sp): self.project = project; self.sp = _canon(sp); self.id = job_id(self.sp)
class Project:
    def __init__(self): self.jobs = {}
    def create_job(self, sp):
        j = Job(self, sp); self.jobs[j.id] = j; return j
    def __len__(self): return _wi(float(len(self.jobs)))
    def find_jobs(self, filt=None):
        out = list(self.jobs.values())
        if filt:
            f = _canon(filt); out = [j for j in out if all(j.sp.get(k) == v for k, v in f.items())]
        return out
    def groupby(self, key):
        groups = {}
        for j in self.jobs.values(): groups.setdefault(j.sp.get(key), []).append(j.id)
        return {k: sorted(v) for k, v in groups.items()}
    def detect_schema(self):
        keys = {}
        for j in self.jobs.values():
            for k, v in j.sp.items(): keys.setdefault(k, set()).add(type(v).__name__)
        return {k: sorted(v) for k, v in keys.items()}
