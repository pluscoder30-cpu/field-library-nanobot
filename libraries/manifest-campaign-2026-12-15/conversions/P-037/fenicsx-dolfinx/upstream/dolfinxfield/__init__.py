"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

def assemble_stiffness(n, h=1.0):
    # 1D linear FEM stiffness, interior nodes n, element size h; returns tridiagonal (diag, off)
    return [2.0/h]*(n), [-1.0/h]*(n-1)
def solve_poisson(n, f=1.0):
    # -u'' = f on (0,1), u(0)=u(1)=0, linear FEM, exact tridiagonal solve
    h = 1.0/(n+1); diag, off = assemble_stiffness(n, h)
    b = [f*h*h/h]*n  # load f*h (lumped) scaled: use b_i = f*h
    b = [f*h]*n
    # Thomas algorithm on (diag, off) with system K u = b where K entries already 1/h-scaled:
    # solve directly
    c = [0.0]*n; d = [0.0]*n
    c[0] = off[0]/diag[0]; d[0] = b[0]/diag[0]
    for i in range(1, n):
        den = diag[i] - off[i-1]*c[i-1]
        c[i] = off[i]/den if i < n-1 else 0.0
        d[i] = (b[i] - off[i-1]*d[i-1])/den
    u = [0.0]*n; u[-1] = d[-1]
    for i in range(n-2, -1, -1): u[i] = d[i] - c[i]*u[i+1]
    return u
def interpolate(n, fn):
    h = 1.0/(n+1); return [fn((i+1)*h) for i in range(n)]
def l2_error(n):
    import math
    u = solve_poisson(n, 1.0); h = 1.0/(n+1)
    exact = [0.5*x*(1-x) for x in [(i+1)*h for i in range(n)]]
    return math.sqrt(h*sum((a-b)**2 for a, b in zip(u, exact)))
def max_nodal(u): return max(u)
