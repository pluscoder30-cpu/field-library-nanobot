"""Brax documented surface — upstream-semantics side (plain form): parallel physics — body states stepped by a semi-implicit integrator over plain position/velocity/force values, kinetic energy and momentum. Plain values throughout."""
def step(positions, velocities, forces, masses, dt):
    np_=[]; nv=[]
    for i in range(len(positions)):
        v=velocities[i]+(forces[i]/masses[i//3])*dt; nv.append(v); np_.append(positions[i]+v*dt)
    return np_, nv
def kinetic_energy(velocities, masses):
    total=0.0
    for b,m in enumerate(masses):
        total+=0.5*m*sum(velocities[3*b+k]**2 for k in range(3))
    return total
def momentum(velocities, masses):
    return [sum(masses[b]*velocities[3*b+k] for b in range(len(masses))) for k in range(3)]
def gravity_step(positions, velocities, masses, dt, g=-9.81):
    forces=[]
    for b,m in enumerate(masses): forces+=[0.0,0.0,m*g]
    return step(positions, velocities, forces, masses, dt)
