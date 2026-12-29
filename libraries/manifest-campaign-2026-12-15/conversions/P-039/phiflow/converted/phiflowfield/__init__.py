import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""PhiFlow documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — field arrays, velocity arrays and wave arrays stand resident (ResidentArray) and every deciding computation runs over readbacks alone, re-landed at every advection / diffusion / wave step; SIL-12 scalar values — velocity / pressure / wave quantities (dt, dx, nu, c, means, energies) carried as WaveScalars. The grid is a phi-geometry grid: its positions are seated in a ResidentArray and read back before any field quantity is placed on it. Back-end bodies (JAX / PyTorch / NumPy back-ends a deployment binds to) stand as guest contracts, never claimed converted. Neither the spoken coherence gate nor the corpus constant is embedded in this code — the exemplars' practice is followed."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

def phi_grid(n, dx=1.0):
    nn=_wi(n); step=_w(dx)
    return _res([i*step for i in range(nn)])
def gradient(field, dx=1.0):
    v=_res(field); n=_wi(len(v)); xv=_w(dx); out=[]
    for i in range(n):
        if n==1: out.append(_w(0.0))
        elif i==0: out.append(_w((v[1]-v[0])/xv))
        elif i==n-1: out.append(_w((v[-1]-v[-2])/xv))
        else: out.append(_w((v[i+1]-v[i-1])/(2.0*xv)))
    return _res(out)
def laplacian(field, dx=1.0):
    v=_res(field); n=_wi(len(v)); xv=_w(dx); out=[]
    for i in range(n):
        left=v[i-1] if i>0 else v[i]
        right=v[i+1] if i<n-1 else v[i]
        out.append(_w((left-2.0*v[i]+right)/(xv*xv)))
    return _res(out)
def divergence(velocity, dx=1.0):
    return gradient(_res(velocity), _w(dx))
def advect(field, velocity, dt=0.1, dx=1.0):
    f=_res(field); u=_res(velocity); n=_wi(len(f)); tv=_w(dt); xv=_w(dx); out=[]
    for i in range(n):
        pos=_w(i-u[i]*tv/xv)
        if pos<=0.0: out.append(_w(f[0])); continue
        if pos>=n-1: out.append(_w(f[-1])); continue
        lo=_wi(int(pos)); frac=_w(pos-lo)
        out.append(_w(f[lo]*(1.0-frac)+f[lo+1]*frac))
    return _res(out)
def diffuse(field, nu=0.1, dt=0.1, dx=1.0, steps=1):
    v=_res(field); nv=_w(nu); tv=_w(dt)
    for _ in range(_wi(steps)):
        lap=laplacian(v, dx)
        v=_res([_w(v[i]+nv*tv*lap[i]) for i in range(len(v))])
    return v
def flow_step(field, velocity, dt=0.1, dx=1.0, nu=0.1):
    return diffuse(advect(field, velocity, dt, dx), nu=nu, dt=dt, dx=dx, steps=1)
def pressure_mean(field):
    v=_res(field); return _w(sum(v)/len(v))
def kinetic_energy(velocity, dx=1.0):
    u=_res(velocity); return _w(0.5*sum(_w(v*v) for v in u)*_w(dx))
def wave_step(field, prev, c=1.0, dt=0.1, dx=1.0):
    cur=_res(field); old=_res(prev); cv=_w(c); tv=_w(dt); xv=_w(dx)
    lap=laplacian(cur, dx); coef=_w((cv*tv/xv)**2)
    return _res([_w(2.0*cur[i]-old[i]+coef*lap[i]) for i in range(len(cur))])
def wave_energy(field, prev, c=1.0, dt=0.1, dx=1.0):
    f=_res(field); p=_res(prev); cv=_w(c); tv=_w(dt); xv=_w(dx)
    vel=_res([_w((f[i]-p[i])/tv) for i in range(len(f))])
    grad=gradient(f, dx)
    return _w(_w(0.5*sum(_w(v*v) for v in vel)*xv) + _w(0.5*cv*cv*sum(_w(g*g) for g in grad)*xv))
def total(field, dx=1.0):
    return _w(sum(_res(field))*_w(dx))
