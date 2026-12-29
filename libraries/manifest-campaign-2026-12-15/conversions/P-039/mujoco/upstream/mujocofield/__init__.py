"""MuJoCo documented surface — upstream-semantics side (plain form): mechanical movement, contact and interaction physics — model, actuator, contact and step over plain joint/body values: actuator force, contact force at the phi^-2 floor, kinetic energy, a joint step and a body step. Plain values throughout. The compiled C engine body stands outside this surface as a guest contract."""
import math
PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_INV2 = PHI ** -2
def actuator_force(control, gain=10.0):
    return gain * control
def actuator_forces(controls, gains):
    return [g * c for (c, g) in zip(controls, gains)]
def contact_force(penetration, stiffness=100.0):
    return stiffness * max(penetration, PHI_INV2)
def contact_forces(penetrations, stiffness=100.0):
    return [contact_force(p, stiffness) for p in penetrations]
def kinetic_energy(velocities, masses):
    total = 0.0
    for b, m in enumerate(masses):
        total += 0.5 * m * sum(velocities[3*b+k]**2 for k in range(3))
    return total
def joint_step(qpos, qvel, torque, mass, dt):
    v = qvel + (torque / mass) * dt
    return qpos + v * dt, v
def step(positions, velocities, forces, masses, dt):
    np_ = []; nv = []
    for i in range(len(positions)):
        v = velocities[i] + (forces[i] / masses[i//3]) * dt; nv.append(v); np_.append(positions[i] + v * dt)
    return np_, nv
