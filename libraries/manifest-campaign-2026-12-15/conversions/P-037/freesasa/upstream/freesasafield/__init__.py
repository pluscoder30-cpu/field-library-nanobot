"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
RADII = {"C": 1.70, "N": 1.55, "O": 1.52, "H": 1.20, "S": 1.80}
def _sphere_points(n):
    pts = []; ga = math.pi*(3.0 - math.sqrt(5.0))
    for i in range(n):
        y = 1.0 - (i/(n-1))*2.0; r = math.sqrt(max(0.0, 1.0-y*y)); th = ga*i
        pts.append((math.cos(th)*r, y, math.sin(th)*r))
    return pts
def atom_sasa(center, radius, others, probe=1.4, npoints=50):
    pts = _sphere_points(npoints); R = radius + probe; exposed = 0
    for p in pts:
        q = (center[0]+R*p[0], center[1]+R*p[1], center[2]+R*p[2]); buried = False
        for (oc, orad) in others:
            d2 = sum((q[k]-oc[k])**2 for k in range(3))
            if d2 < (orad+probe)**2: buried = True; break
        if not buried: exposed += 1
    return 4.0*math.pi*R*R*exposed/npoints
def total_sasa(positions, elements, probe=1.4):
    atoms = [(positions[i], RADII[elements[i]]) for i in range(len(positions))]
    return sum(atom_sasa(c, r, atoms[:i]+atoms[i+1:], probe) for i, (c, r) in enumerate(atoms))
def per_atom_sasa(positions, elements, probe=1.4):
    atoms = [(positions[i], RADII[elements[i]]) for i in range(len(positions))]
    return [atom_sasa(c, r, atoms[:i]+atoms[i+1:], probe) for i, (c, r) in enumerate(atoms)]
def free_atom_sasa(element, probe=1.4):
    R = RADII[element] + probe; return 4.0*math.pi*R*R
