"""OpenMM documented surface — upstream-semantics side (plain form): molecular dynamics and atomic interactions — harmonic bond energy/force, Lennard-Jones nonbonded energy, total energy and a Verlet step over plain atomic values. Plain values throughout. The compiled platform bodies stand outside this surface."""
import math
def bond_energy(length, k=100.0, r0=1.5): return 0.5*k*(length-r0)**2
def bond_force_scalar(length, k=100.0, r0=1.5): return -k*(length-r0)
def nonbonded_energy(r, eps=0.5, sig=1.0):
    sr6=(sig/r)**6; return 4.0*eps*(sr6*sr6-sr6)
def _dist(a,b): return math.sqrt(sum((a[k]-b[k])**2 for k in range(3)))
def total_energy(positions, bonds, k=100.0, r0=1.5, eps=0.5, sig=1.0):
    pts=[positions[i:i+3] for i in range(0,len(positions),3)]; total=0.0
    for (i,j) in bonds: total+=bond_energy(_dist(pts[i],pts[j]),k,r0)
    bonded=set(bonds)|set((j,i) for (i,j) in bonds)
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            if (i,j) not in bonded: total+=nonbonded_energy(_dist(pts[i],pts[j]),eps,sig)
    return total
def verlet_step(positions, velocities, masses, bonds, dt, k=100.0, r0=1.5):
    def forces(pos):
        pts=[pos[i:i+3] for i in range(0,len(pos),3)]; f=[0.0]*len(pos)
        for (i,j) in bonds:
            d=[pts[i][t]-pts[j][t] for t in range(3)]; r=_dist(pts[i],pts[j]); fs=bond_force_scalar(r,k,r0)
            for t in range(3):
                fv=fs*d[t]/r; f[3*i+t]+=fv; f[3*j+t]-=fv
        return f
    f0=forces(positions); np_=[positions[i]+velocities[i]*dt+0.5*(f0[i]/masses[i//3])*dt*dt for i in range(len(positions))]
    f1=forces(np_); nv=[velocities[i]+0.5*((f0[i]+f1[i])/masses[i//3])*dt for i in range(len(positions))]
    return np_, nv
