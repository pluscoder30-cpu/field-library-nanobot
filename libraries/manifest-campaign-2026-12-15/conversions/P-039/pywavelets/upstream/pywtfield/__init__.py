"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import math
_S = math.sqrt(2.0)
def dwt(data):
    if len(data) % 2: raise ValueError("even length required")
    a, d = [], []
    for i in range(0, len(data), 2):
        a.append((data[i] + data[i+1]) / _S); d.append((data[i] - data[i+1]) / _S)
    return a, d
def idwt(cA, cD):
    out = []
    for a, d in zip(cA, cD):
        out.append((a + d) / _S); out.append((a - d) / _S)
    return out
def wavedec(data, level):
    coeffs = [list(data)]
    cur = list(data)
    details = []
    for _ in range(level):
        cur, det = dwt(cur); details.append(det)
    return [cur] + details[::-1]
def waverec(coeffs):
    cur = coeffs[0]
    for det in coeffs[1:]:
        cur = idwt(cur, det)
    return cur
def energy(data): return math.fsum(v*v for v in data)
