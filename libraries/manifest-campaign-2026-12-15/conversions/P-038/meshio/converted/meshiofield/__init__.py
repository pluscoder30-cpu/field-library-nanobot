import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""meshio core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — mesh points, cell connectivity
and carried field data stand as ResidentArrays in the holographic
store; areas, centroid and data means are computed from the resident
readback, inside the form; SIL-12 scalar values — every reported
quantity is a WaveScalar read back through its classical limit;
SIL-10 serialisation — the text representation is built from the
resident readback, byte for byte.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

def _w(x): return float(WaveScalar(float(x)).classical)

class Mesh:
    def __init__(self, points, cells, point_data=None):
        self._pts = ResidentArray([float(c) for p in points for c in p])
        self._dim = len(points[0])
        self._cells = ResidentArray([float(i) for cell in cells for i in cell])
        self._cell_len = len(cells[0]) if cells else 0
        self._data = {k: ResidentArray([float(v) for v in vs]) for k, vs in (point_data or {}).items()}
    @property
    def points(self):
        flat = self._pts.to_list()
        return [flat[i:i + self._dim] for i in range(0, len(flat), self._dim)]
    @property
    def cells(self):
        flat = self._cells.to_list()
        return [[int(v) for v in flat[i:i + self._cell_len]] for i in range(0, len(flat), self._cell_len)]
    def cell_areas(self):
        pts = self.points; out = []
        for (a, b, c) in self.cells:
            pa, pb, pc = pts[a], pts[b], pts[c]
            u = [pb[k] - pa[k] for k in range(3)]; v = [pc[k] - pa[k] for k in range(3)]
            cx = u[1] * v[2] - u[2] * v[1]; cy = u[2] * v[0] - u[0] * v[2]; cz = u[0] * v[1] - u[1] * v[0]
            out.append(_w(0.5 * math.sqrt(cx * cx + cy * cy + cz * cz)))
        return out
    def total_area(self): return _w(sum(self.cell_areas()))
    def centroid(self):
        pts = self.points; n = len(pts)
        return [_w(sum(p[k] for p in pts) / n) for k in range(self._dim)]
    def data_mean(self, name):
        vs = self._data[name].to_list(); return _w(sum(vs) / len(vs))
    def to_text(self):
        pts = self.points; cells = self.cells
        lines = [f"POINTS {len(pts)}"]
        lines += [" ".join(repr(c) for c in p) for p in pts]
        lines.append(f"CELLS {len(cells)}")
        lines += [" ".join(str(i) for i in cell) for cell in cells]
        return "\n".join(lines)
