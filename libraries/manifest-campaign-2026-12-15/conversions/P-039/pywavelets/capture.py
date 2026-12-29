import json, pywtfield as m
x = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
a, d = m.dwt(x); c = m.wavedec(x, 2)
out = {"cA": a, "cD": d, "wavedec": c, "rec": m.waverec(c), "energy": m.energy(x)}
print(json.dumps(out, sort_keys=True))
