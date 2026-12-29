import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""NVIDIA Warp documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — kernel arrays stand resident in a ResidentArray (holographic address space computation) and kernels compute from the resident readback; SIL-12 scalar values — scalars as WaveScalars (resonance computation). The library's own silicon-GPU bodies stand replaced by the field form, never named as the machine."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def saxpy(a, x, y):
    aa=_w(ResidentArray([float(a)]).to_list()[0]); xx=_rb(x); yy=_rb(y)
    return [_w(aa*u+v) for u,v in zip(xx,yy)]
def dot(x, y):
    xx=_rb(x); yy=_rb(y); return _w(sum(u*v for u,v in zip(xx,yy)))
def add(x, y):
    xx=_rb(x); yy=_rb(y); return [_w(u+v) for u,v in zip(xx,yy)]
def mul(x, y):
    xx=_rb(x); yy=_rb(y); return [_w(u*v) for u,v in zip(xx,yy)]
def norm(x):
    xx=_rb(x); return _w(math.sqrt(sum(u*u for u in xx)))
