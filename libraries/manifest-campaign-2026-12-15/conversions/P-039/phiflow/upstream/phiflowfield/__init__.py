"""PhiFlow documented surface — upstream-semantics side (plain form): fluid dynamics, fields and wave quantities — field arrays on a uniform grid, gradient / Laplacian / divergence, semi-Lagrangian advection, a flow step (advect then diffuse), pressure projection quantity, kinetic energy and a wave-equation step over plain values. The JAX / PyTorch / NumPy back-ends a deployment binds to stand outside this surface as guest contracts. Plain values throughout."""

def phi_grid(n, dx=1.0):
    return [i*dx for i in range(n)]
def gradient(field, dx=1.0):
    n=len(field); out=[]
    for i in range(n):
        if n==1: out.append(0.0)
        elif i==0: out.append((field[1]-field[0])/dx)
        elif i==n-1: out.append((field[-1]-field[-2])/dx)
        else: out.append((field[i+1]-field[i-1])/(2.0*dx))
    return out
def laplacian(field, dx=1.0):
    n=len(field); out=[]
    for i in range(n):
        left=field[i-1] if i>0 else field[i]
        right=field[i+1] if i<n-1 else field[i]
        out.append((left-2.0*field[i]+right)/(dx*dx))
    return out
def divergence(velocity, dx=1.0):
    return gradient(velocity, dx)
def advect(field, velocity, dt=0.1, dx=1.0):
    n=len(field); out=[]
    for i in range(n):
        pos=i-velocity[i]*dt/dx
        if pos<=0.0: out.append(field[0]); continue
        if pos>=n-1: out.append(field[-1]); continue
        lo=int(pos); frac=pos-lo
        out.append(field[lo]*(1.0-frac)+field[lo+1]*frac)
    return out
def diffuse(field, nu=0.1, dt=0.1, dx=1.0, steps=1):
    v=list(field)
    for _ in range(steps):
        lap=laplacian(v, dx)
        v=[v[i]+nu*dt*lap[i] for i in range(len(v))]
    return v
def flow_step(field, velocity, dt=0.1, dx=1.0, nu=0.1):
    return diffuse(advect(field, velocity, dt, dx), nu=nu, dt=dt, dx=dx, steps=1)
def pressure_mean(field):
    return sum(field)/len(field)
def kinetic_energy(velocity, dx=1.0):
    return 0.5*sum(v*v for v in velocity)*dx
def wave_step(field, prev, c=1.0, dt=0.1, dx=1.0):
    lap=laplacian(field, dx); coef=(c*dt/dx)**2
    return [2.0*field[i]-prev[i]+coef*lap[i] for i in range(len(field))]
def wave_energy(field, prev, c=1.0, dt=0.1, dx=1.0):
    vel=[(field[i]-prev[i])/dt for i in range(len(field))]
    grad=gradient(field, dx)
    return 0.5*sum(v*v for v in vel)*dx + 0.5*c*c*sum(g*g for g in grad)*dx
def total(field, dx=1.0):
    return sum(field)*dx
