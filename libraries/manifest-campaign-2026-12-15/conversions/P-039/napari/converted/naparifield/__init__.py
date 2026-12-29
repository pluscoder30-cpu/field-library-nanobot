import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Napari documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — image arrays stand resident and viewing/measurement quantities are computed from the resident readback; SIL-12 scalar values — intensities carried as WaveScalars."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def mean_intensity(image):
    im=_rb(image); return _w(sum(im)/len(im))
def contrast(image):
    im=_rb(image); return _w(max(im)-min(im))
def max_projection(image, rows, cols):
    im=_rb(image); return [_w(max(im[r*cols+c] for r in range(rows))) for c in range(cols)]
def mean_projection(image, rows, cols):
    im=_rb(image); return [_w(sum(im[r*cols+c] for r in range(rows))/rows) for c in range(cols)]
def blend(a, b, alpha):
    x=_rb(a); y=_rb(b); al=_w(ResidentArray([float(alpha)]).to_list()[0])
    return [_w(al*u+(1-al)*v) for u,v in zip(x,y)]
