"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
def centroid(coords):
    n = len(coords)
    return tuple(sum(c[k] for c in coords)/n for k in range(3))
def rmsd(a, b):
    n = len(a)
    return math.sqrt(sum(sum((a[i][k]-b[i][k])**2 for k in range(3)) for i in range(n))/n)
def rmsd_aligned(a, b):
    ca, cb = centroid(a), centroid(b)
    aa = [(c[0]-ca[0], c[1]-ca[1], c[2]-ca[2]) for c in a]
    bb = [(c[0]-cb[0], c[1]-cb[1], c[2]-cb[2]) for c in b]
    return rmsd(aa, bb)
def radius_of_gyration(coords):
    c = centroid(coords); n = len(coords)
    return math.sqrt(sum(sum((p[k]-c[k])**2 for k in range(3)) for p in coords)/n)
def distance_matrix(coords):
    n = len(coords)
    return [[math.sqrt(sum((coords[i][k]-coords[j][k])**2 for k in range(3))) for j in range(n)] for i in range(n)]
