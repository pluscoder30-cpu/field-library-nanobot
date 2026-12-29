"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
def kernel(r, h):
    q = r/h
    if q >= 2.0: return 0.0
    f = 1 - 1.5*q*q + 0.75*q**3 if q < 1.0 else 0.25*(2.0 - q)**3
    return f/(math.pi * h**3)
def _dist(a, b): return math.sqrt(sum((a[k]-b[k])**2 for k in range(3)))
def density(positions, masses, h):
    n = len(positions)
    return [sum(masses[j]*kernel(_dist(positions[i], positions[j]), h) for j in range(n)) for i in range(n)]
def pressure(rho, rho0, c0): return c0*c0*(rho - rho0)
def euler_step(positions, velocities, accelerations, dt):
    v = [[velocities[i][k] + accelerations[i][k]*dt for k in range(3)] for i in range(len(positions))]
    x = [[positions[i][k] + v[i][k]*dt for k in range(3)] for i in range(len(positions))]
    return x, v
