import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""SimpleITK documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — image arrays and masks stand resident and measured quantities are computed from the resident readback; SIL-12 scalar values — measured quantities carried as WaveScalars."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def mean_intensity(image):
    im=_rb(image); return _w(sum(im)/len(im))
def threshold(image, lower, upper=None):
    im=_rb(image); lo=_w(ResidentArray([float(lower)]).to_list()[0])
    up=None if upper is None else _w(ResidentArray([float(upper)]).to_list()[0])
    return [_w(1.0) if (v>=lo and (up is None or v<=up)) else _w(0.0) for v in im]
def dice(a, b):
    x=_rb(a); y=_rb(b)
    inter=sum(1 for u,v in zip(x,y) if u and v); sa=sum(1 for u in x if u); sb=sum(1 for v in y if v)
    return _w(2.0*inter/(sa+sb)) if (sa+sb) else _w(1.0)
def mask_centroid(mask, rows, cols):
    m=_rb(mask); pts=[(i//cols,i%cols) for i,v in enumerate(m) if v]
    return [_w(sum(p[0] for p in pts)/len(pts)), _w(sum(p[1] for p in pts)/len(pts))]
def translate(image, rows, cols, dr, dc):
    im=_rb(image); out=[0.0]*(rows*cols)
    for r in range(rows):
        for c in range(cols):
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols: out[nr*cols+nc]=im[r*cols+c]
    return [_w(v) for v in out]
