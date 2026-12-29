"""Genesis documented surface — upstream-semantics side (plain form): multi-physics and particle simulation, scene/entity surface — spring force/energy between particles, kinetic and gravitational energies, total energy and a semi-implicit step over plain particle/body values. Plain values throughout. The compiled multi-physics kernel bodies stand outside this surface as guest contracts."""
import math
def spring_energy(length, k=100.0, r0=1.0): return 0.5*k*(length-r0)**2
def spring_force_scalar(length, k=100.0, r0=1.0): return -k*(length-r0)
def kinetic_energy(velocities, masses):
    total=0.0
    for b,m in enumerate(masses):
        total+=0.5*m*sum(velocities[3*b+t]**2 for t in range(3))
    return total
def _dist(a,b): return math.sqrt(sum((a[t]-b[t])**2 for t in range(3)))
def total_energy(positions, velocities, masses, bonds, k=100.0, r0=1.0, g=-9.81):
    pts=[positions[i:i+3] for i in range(0,len(positions),3)]; total=kinetic_energy(velocities,masses)
    for (i,j) in bonds: total+=spring_energy(_dist(pts[i],pts[j]),k,r0)
    for b,m in enumerate(masses): total+=-m*g*pts[b][2]
    return total
def step(positions, velocities, masses, bonds, dt, k=100.0, r0=1.0, g=-9.81):
    pts=[positions[i:i+3] for i in range(0,len(positions),3)]; f=[0.0]*len(positions)
    for b,m in enumerate(masses): f[3*b+2]+=m*g
    for (i,j) in bonds:
        dd=[pts[i][t]-pts[j][t] for t in range(3)]; r=_dist(pts[i],pts[j]); fs=spring_force_scalar(r,k,r0)
        for t in range(3):
            fv=fs*dd[t]/r; f[3*i+t]+=fv; f[3*j+t]-=fv
    nv=[velocities[i]+(f[i]/masses[i//3])*dt for i in range(len(positions))]
    np_=[positions[i]+nv[i]*dt for i in range(len(positions))]
    return np_, nv
def scene_energy(entities, k=100.0, r0=1.0, g=-9.81):
    return sum(total_energy(e["positions"],e["velocities"],e["masses"],e["bonds"],k,r0,g) for e in entities)
def scene_step(entities, dt, k=100.0, r0=1.0, g=-9.81):
    out=[]
    for e in entities:
        p,v=step(e["positions"],e["velocities"],e["masses"],e["bonds"],dt,k,r0,g)
        out.append({"positions":p,"velocities":v,"masses":list(e["masses"]),"bonds":list(e["bonds"])})
    return out
