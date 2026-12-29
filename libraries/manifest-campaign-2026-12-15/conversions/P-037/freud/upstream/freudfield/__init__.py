"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
def _dist(a, b, box):
    ds = []
    for k in range(3):
        d = a[k]-b[k]
        if box: d -= box[k]*round(d/box[k])
        ds.append(d)
    return math.sqrt(sum(v*v for v in ds))
def rdf(positions, box=None, rmax=3.0, bins=6):
    n = len(positions); hist = [0]*bins; dr = rmax/bins; vol_box = 1.0
    if box: vol_box = box[0]*box[1]*box[2]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            d = _dist(positions[i], positions[j], box)
            if d < rmax: hist[int(d/dr)] += 1
    density = n/vol_box if box else 1.0; out = []
    for b in range(bins):
        r = (b+0.5)*dr; shell = 4.0*math.pi*r*r*dr
        out.append(hist[b]/(n*density*shell) if shell > 0 else 0.0)
    return out
def neighbor_count(positions, cutoff, box=None):
    return [sum(1 for j in range(len(positions)) if j != i and _dist(positions[i], positions[j], box) < cutoff)
            for i in range(len(positions))]
def msd(ref, cur, box=None):
    n = len(ref); return sum(_dist(ref[i], cur[i], box)**2 for i in range(n))/n
def mean_distance(positions, box=None):
    ds = [_dist(positions[i], positions[j], box) for i in range(len(positions)) for j in range(i+1, len(positions))]
    return sum(ds)/len(ds) if ds else 0.0
