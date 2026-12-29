"""NVIDIA Warp documented surface — upstream-semantics side (plain form): high-performance numerical and physics kernels — saxpy, dot, add, mul and norm kernels over plain value arrays. Plain values throughout. The library's silicon-GPU bodies stand outside this surface."""
import math
def saxpy(a, x, y): return [a*u+v for u,v in zip(x,y)]
def dot(x, y): return sum(u*v for u,v in zip(x,y))
def add(x, y): return [u+v for u,v in zip(x,y)]
def mul(x, y): return [u*v for u,v in zip(x,y)]
def norm(x): return math.sqrt(sum(u*u for u in x))
