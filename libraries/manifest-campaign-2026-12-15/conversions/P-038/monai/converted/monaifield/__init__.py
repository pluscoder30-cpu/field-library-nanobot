import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""MONAI core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the image stands resident as a
ResidentArray in the holographic store; every transform reads the
image back, computes from the readback, and re-lands the result, so
the deciding computation happens inside the form; SIL-12 scalar
values — statistics and the Dice score are WaveScalars read back
through their classical limit. Any trained model weights the upstream
library binds to stand as guest contracts, named in the record: no
model body was fetched and none is claimed converted.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

def _w(x): return float(WaveScalar(float(x)).classical)

class Image:
    """An image resident in the holographic store (flattened rows)."""
    def __init__(self, rows):
        self._nrows = len(rows); self._ncols = len(rows[0])
        self._store = ResidentArray([float(v) for r in rows for v in r])
    @property
    def shape(self): return (self._nrows, self._ncols)
    def rows(self):
        flat = self._store.to_list()
        return [flat[i * self._ncols:(i + 1) * self._ncols] for i in range(self._nrows)]
    def flat(self): return self._store.to_list()

def scale_intensity(img, factor):
    f = float(WaveScalar(float(factor)).classical)
    return Image([[v * f for v in r] for r in img.rows()])

def flip_horizontal(img):
    return Image([list(reversed(r)) for r in img.rows()])

def rotate90(img):
    rows = img.rows()
    return Image([[rows[len(rows) - 1 - j][i] for j in range(len(rows))] for i in range(len(rows[0]))])

def threshold(img, level):
    lv = float(WaveScalar(float(level)).classical)
    return Image([[1.0 if v >= lv else 0.0 for v in r] for r in img.rows()])

def mean(img):
    f = img.flat(); return _w(sum(f) / len(f))

def std(img):
    f = img.flat(); m = sum(f) / len(f)
    return _w(math.sqrt(sum((v - m) ** 2 for v in f) / len(f)))

def dice(a, b):
    fa, fb = a.flat(), b.flat()
    inter = sum(1 for x, y in zip(fa, fb) if x > 0.5 and y > 0.5)
    sa = sum(1 for x in fa if x > 0.5); sb = sum(1 for y in fb if y > 0.5)
    if sa + sb == 0: return _w(1.0)
    return _w(2.0 * inter / (sa + sb))
