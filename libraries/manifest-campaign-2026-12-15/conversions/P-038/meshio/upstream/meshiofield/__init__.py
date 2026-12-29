"""meshio core documented surface — upstream-semantics side (plain form).

Mesh format conversion and processing at the documented surface: a
mesh of points and cells, carried field data, derived quantities
(cell areas, centroid), and a deterministic text representation.
"""
import math

class Mesh:
    def __init__(self, points, cells, point_data=None):
        self.points = [[float(c) for c in p] for p in points]
        self.cells = [[int(i) for i in cell] for cell in cells]
        self.point_data = {k: [float(v) for v in vs] for k, vs in (point_data or {}).items()}
    def cell_areas(self):
        out = []
        for (a, b, c) in self.cells:
            pa, pb, pc = self.points[a], self.points[b], self.points[c]
            u = [pb[k] - pa[k] for k in range(3)]; v = [pc[k] - pa[k] for k in range(3)]
            cx = u[1] * v[2] - u[2] * v[1]; cy = u[2] * v[0] - u[0] * v[2]; cz = u[0] * v[1] - u[1] * v[0]
            out.append(0.5 * math.sqrt(cx * cx + cy * cy + cz * cz))
        return out
    def total_area(self): return sum(self.cell_areas())
    def centroid(self):
        n = len(self.points)
        return [sum(p[k] for p in self.points) / n for k in range(3)]
    def data_mean(self, name):
        vs = self.point_data[name]; return sum(vs) / len(vs)
    def to_text(self):
        lines = [f"POINTS {len(self.points)}"]
        lines += [" ".join(repr(c) for c in p) for p in self.points]
        lines.append(f"CELLS {len(self.cells)}")
        lines += [" ".join(str(i) for i in cell) for cell in self.cells]
        return "\n".join(lines)
