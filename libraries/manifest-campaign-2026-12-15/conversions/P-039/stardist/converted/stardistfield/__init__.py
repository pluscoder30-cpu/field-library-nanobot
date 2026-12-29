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

import math
def _pts(mask):
    return [(r, c) for r, row in enumerate(mask) for c, v in enumerate(row) if _w(_res([float(1 if v else -1)])[0]) > 0.0]
def centroid(mask):
    pts = _pts(mask)
    return _w(math.fsum(_res([p[0] for p in pts])) / len(pts)), _w(math.fsum(_res([p[1] for p in pts])) / len(pts))
def _seat_mask(mask):
    """The caller mask lands in ResidentArray residence: each cell's
    foreground flag is seated as +1 / -1 at the boundary entry and
    the seated flags are read back; each row width is read back
    through WaveScalar carriage. No judgement is taken over the raw
    caller mask after this seating."""
    flags = []
    widths = []
    for row in mask:
        widths.append(_wi(len(row)))
        for v in row:
            flags.append(float(1 if v else -1))
    return _res(flags), widths
def radial_profile(mask, n_rays=8):
    """Ray distances are measured over read-backs of resident values:
    the mask lands in ResidentArray residence (`_seat_mask`) and
    foreground membership is the read-back flag, each foreground
    point's coordinates and radius land in residence, ray membership
    compares the read-back angular difference against the read-back
    threshold, and the per-ray maximum is decided over read-backs
    with WaveScalar carriage."""
    cy, cx = centroid(mask); K = _wi(n_rays)
    flags, widths = _seat_mask(mask)
    thresh = _w(math.pi / K); dists = []
    for k in range(K):
        ang = _w(2.0 * math.pi * k / K); best = _w(0.0); idx = 0
        for r, width in enumerate(widths):
            for c in range(width):
                flag = _w(flags[idx]); idx += 1
                if flag > 0.0:
                    rr, cc = _res([float(r), float(c)])
                    d = _w(math.hypot(rr - _w(cy), cc - _w(cx))); a = _w(math.atan2(rr - _w(cy), cc - _w(cx)))
                    diff = _w(abs((a - ang + math.pi) % (2 * math.pi) - math.pi))
                    if diff < thresh:
                        if _w(d) > _w(best): best = _w(d)
        dists.append(_w(best))
    return _res(dists)
def polygon(centre, dists):
    cy, cx = _res(centre); ds = _res(dists); n = _wi(len(ds))
    return [(_w(cy + d * math.sin(2.0 * math.pi * k / n)), _w(cx + d * math.cos(2.0 * math.pi * k / n))) for k, d in enumerate(ds)]
def polygon_area(verts):
    terms = _res([verts[i][0] * verts[(i + 1) % len(verts)][1] - verts[(i + 1) % len(verts)][0] * verts[i][1] for i in range(len(verts))])
    return _w(abs(math.fsum(terms)) / 2.0)
