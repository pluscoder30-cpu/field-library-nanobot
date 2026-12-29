import json, signacfield as m
p = m.Project()
for sp in [{"k": "x", "v": 1}, {"k": "x", "v": 2}, {"k": "y", "v": 3}]: p.create_job(sp)
out = {"n": len(p), "groups": p.groupby("k"), "schema": p.detect_schema(), "found": len(p.find_jobs({"k": "x"}))}
print(json.dumps(out, sort_keys=True))
