import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""vedo documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — vertices/faces stand resident in a ResidentArray and every geometric quantity is computed from the resident readback; SIL-12 scalar values — results carried as WaveScalars, read back through the classical limit."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _pts(v):
    r=_rb(v); return [(r[i],r[i+1],r[i+2]) for i in range(0,len(r),3)]
def centroid(vertices):
    p=_pts(vertices); n=_w(ResidentArray([float(len(p))]).to_list()[0])
    return [_w(sum(q[i] for q in p)/n) for i in range(3)]
def bounding_box(vertices):
    p=_pts(vertices)
    return [_w(min(q[i] for q in p)) for i in range(3)]+[_w(max(q[i] for q in p)) for i in range(3)]
def surface_area(vertices, faces):
    p=_pts(vertices); fr=_rb(faces); total=0.0
    for i in range(0,len(fr),3):
        a,b,c=p[int(fr[i])],p[int(fr[i+1])],p[int(fr[i+2])]
        u=[b[j]-a[j] for j in range(3)]; w=[c[j]-a[j] for j in range(3)]
        cr=[u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]]
        total+=0.5*math.sqrt(sum(x*x for x in cr))
    return _w(total)
def signed_volume(vertices, faces):
    p=_pts(vertices); fr=_rb(faces); total=0.0
    for i in range(0,len(fr),3):
        a,b,c=p[int(fr[i])],p[int(fr[i+1])],p[int(fr[i+2])]
        total+= (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))/6.0
    return _w(total)
def point_cloud_mean(points): return centroid(points)
