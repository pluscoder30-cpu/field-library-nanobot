"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import math
def centroid(mask):
    pts = [(r, c) for r, row in enumerate(mask) for c, v in enumerate(row) if v]
    return math.fsum(p[0] for p in pts) / len(pts), math.fsum(p[1] for p in pts) / len(pts)
def radial_profile(mask, n_rays=8):
    cy, cx = centroid(mask); dists = []
    for k in range(n_rays):
        ang = 2.0 * math.pi * k / n_rays; best = 0.0
        for r, row in enumerate(mask):
            for c, v in enumerate(row):
                if v:
                    d = math.hypot(r - cy, c - cx); a = math.atan2(r - cy, c - cx)
                    if abs((a - ang + math.pi) % (2 * math.pi) - math.pi) < math.pi / n_rays: best = max(best, d)
        dists.append(best)
    return dists
def polygon(centre, dists):
    cy, cx = centre; n = len(dists)
    return [(cy + d * math.sin(2.0 * math.pi * k / n), cx + d * math.cos(2.0 * math.pi * k / n)) for k, d in enumerate(dists)]
def polygon_area(verts):
    s = 0.0
    for i in range(len(verts)):
        x1, y1 = verts[i]; x2, y2 = verts[(i + 1) % len(verts)]; s += x1 * y2 - x2 * y1
    return abs(s) / 2.0
