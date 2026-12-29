"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

def diffuse(values, D=1.0, dt=0.01, dx=1.0, steps=1):
    v = list(values); n = len(v)
    for _ in range(steps):
        nv = list(v)
        for i in range(n):
            lap = ((v[i+1]-v[i]) if i < n-1 else 0.0) - ((v[i]-v[i-1]) if i > 0 else 0.0)
            nv[i] = v[i] + D*dt/(dx*dx)*lap
        v = nv
    return v
def face_fluxes(values, D=1.0, dx=1.0):
    return [-D*(values[i+1]-values[i])/dx for i in range(len(values)-1)]
def total_mass(values, dx=1.0): return sum(values)*dx
def max_value(values): return max(values)
def steady_state(n, left=1.0, right=0.0):
    return [left + (right-left)*i/(n-1) for i in range(n)]
