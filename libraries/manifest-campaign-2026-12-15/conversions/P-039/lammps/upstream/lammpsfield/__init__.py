"""LAMMPS documented surface — upstream-semantics side (plain form): large-scale particle and molecular dynamics — Lennard-Jones pair energy/force, total pair energy and a velocity-Verlet step over plain particle values. Plain values throughout. The compiled body stands outside this surface as a guest contract."""
import math
def _dist(a,b): return math.sqrt(sum((a[k]-b[k])**2 for k in range(3)))
def pair_energy(r, eps=1.0, sig=1.0):
    sr6=(sig/r)**6; return 4.0*eps*(sr6*sr6-sr6)
def pair_force_scalar(r, eps=1.0, sig=1.0):
    sr6=(sig/r)**6; return 24.0*eps*(2.0*sr6*sr6-sr6)/r
def total_energy(positions, eps=1.0, sig=1.0):
    pts=[positions[i:i+3] for i in range(0,len(positions),3)]; total=0.0
    for i in range(len(pts)):
        for j in range(i+1,len(pts)): total+=pair_energy(_dist(pts[i],pts[j]),eps,sig)
    return total
def compute_forces(positions, eps=1.0, sig=1.0):
    pts=[positions[i:i+3] for i in range(0,len(positions),3)]; forces=[0.0]*len(positions)
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            d=[pts[i][k]-pts[j][k] for k in range(3)]; r=_dist(pts[i],pts[j]); fs=pair_force_scalar(r,eps,sig)
            for k in range(3):
                f=fs*d[k]/r; forces[3*i+k]+=f; forces[3*j+k]-=f
    return forces
def verlet_step(positions, velocities, masses, dt, eps=1.0, sig=1.0):
    f0=compute_forces(positions,eps,sig); np_=[]
    for i in range(len(positions)): np_.append(positions[i]+velocities[i]*dt+0.5*(f0[i]/masses[i//3])*dt*dt)
    f1=compute_forces(np_,eps,sig); nv=[]
    for i in range(len(positions)): nv.append(velocities[i]+0.5*((f0[i]+f1[i])/masses[i//3])*dt)
    return np_, nv
def kinetic_energy(velocities, masses):
    total=0.0
    for b,m in enumerate(masses): total+=0.5*m*sum(velocities[3*b+k]**2 for k in range(3))
    return total
