"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
def lj_energy(r, sigma=1.0, epsilon=1.0):
    if r <= 0: raise ValueError("r must be positive")
    sr6 = (sigma/r)**6; return 4.0*epsilon*(sr6*sr6 - sr6)
def lj_force_scalar(r, sigma=1.0, epsilon=1.0):
    sr6 = (sigma/r)**6; return 24.0*epsilon*(2.0*sr6*sr6 - sr6)/r
def compute_forces(positions, box=None, sigma=1.0, epsilon=1.0, rcut=2.5):
    n = len(positions); forces = [[0.0]*3 for _ in range(n)]; energy = 0.0
    for i in range(n):
        for j in range(i+1, n):
            d = [positions[i][k]-positions[j][k] for k in range(3)]
            if box:
                d = [d[k] - box[k]*round(d[k]/box[k]) for k in range(3)]
            r = math.sqrt(sum(v*v for v in d))
            if r < rcut and r > 0:
                f = lj_force_scalar(r, sigma, epsilon)
                for k in range(3):
                    forces[i][k] += f*d[k]/r; forces[j][k] -= f*d[k]/r
                energy += lj_energy(r, sigma, epsilon)
    return forces, energy
def verlet_step(positions, velocities, forces, dt, mass=1.0):
    n = len(positions)
    new_pos = [[positions[i][k] + velocities[i][k]*dt + 0.5*forces[i][k]/mass*dt*dt for k in range(3)] for i in range(n)]
    return new_pos
def kinetic_energy(velocities, mass=1.0):
    return 0.5*mass*sum(v*v for vel in velocities for v in vel)
