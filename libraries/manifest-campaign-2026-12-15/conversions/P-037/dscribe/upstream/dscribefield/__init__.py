"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
def centre_of_mass(positions, masses):
    n = len(positions); tot = sum(masses)
    return tuple(sum(masses[i]*positions[i][k] for i in range(n))/tot for k in range(3))
def pairwise_distances(positions):
    out = []
    for i in range(len(positions)):
        for j in range(i+1, len(positions)):
            d = math.sqrt(sum((positions[i][k]-positions[j][k])**2 for k in range(3)))
            out.append(d)
    return out
def coulomb_matrix(positions, charges):
    n = len(positions); rows = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j: row.append(0.5*charges[i]**2.4)
            else:
                d = math.sqrt(sum((positions[i][k]-positions[j][k])**2 for k in range(3)))
                row.append(charges[i]*charges[j]/d)
        rows.append(row)
    return rows
def descriptor_vector(positions, charges):
    m = coulomb_matrix(positions, charges)
    norms = sorted((math.sqrt(sum(v*v for v in row)) for row in m), reverse=True)
    return norms
def soap_like(positions, charges, rcut=6.0):
    ds = pairwise_distances(positions)
    return sum(math.exp(-d*d/(2*1.0))*math.exp(-((d-rcut)**2)) if d < rcut else 0.0 for d in ds)
