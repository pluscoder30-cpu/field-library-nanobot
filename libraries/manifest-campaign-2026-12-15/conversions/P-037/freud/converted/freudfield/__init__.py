import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

import math
def _dist(a, b, box):
    av, bv = _res(a), _res(b); ds = []
    for k in range(3):
        d = _w(av[k]-bv[k])
        if box: d = _w(d - _w(box[k])*round(d/_w(box[k])))
        ds.append(d)
    return _w(math.sqrt(sum(_w(v*v) for v in ds)))
def rdf(positions, box=None, rmax=3.0, bins=6):
    pos = [_res(p) for p in positions]; n = _wi(len(pos)); hist = _res([0]*_wi(bins))
    rm, bn = _w(rmax), _wi(bins); dr = _w(rm/bn); vol_box = _w(1.0)
    if box: vol_box = _w(_w(box[0])*_w(box[1])*_w(box[2]))
    for i in range(n):
        for j in range(n):
            if i == j: continue
            d = _dist(pos[i], pos[j], box)
            if d < rm:
                idx = int(_w(d/dr))
                hist = _res([_w(hist[b] + 1.0) if b == idx else hist[b] for b in range(bn)])
    density = _w(n/vol_box) if box else 1.0; out = []
    for b in range(bn):
        r = _w((b+0.5)*dr); shell = _w(4.0*math.pi*r*r*dr)
        out.append(_w(hist[b]/(n*density*shell)) if shell > 0 else 0.0)
    return _res(out)
def neighbor_count(positions, cutoff, box=None):
    pos = [_res(p) for p in positions]; co = _w(cutoff)
    return [_wi(sum(1 for j in range(len(pos)) if j != i and _dist(pos[i], pos[j], box) < co))
            for i in range(len(pos))]
def msd(ref, cur, box=None):
    r = [_res(p) for p in ref]; c = [_res(p) for p in cur]; n = _wi(len(r))
    return _w(sum(_w(_dist(r[i], c[i], box)**2) for i in range(n))/n)
def mean_distance(positions, box=None):
    pos = [_res(p) for p in positions]
    ds = _res([_dist(pos[i], pos[j], box) for i in range(len(pos)) for j in range(i+1, len(pos))])
    return _w(sum(ds)/len(ds)) if ds else _w(0.0)
