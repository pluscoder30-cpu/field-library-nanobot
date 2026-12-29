import json
import atomate2field as at
jobs = [at.Job("prep", priority=1, output=1.5), at.Job("main", priority=9, output=2.5),
        at.Job("post", priority=5, output=4.0)]
f = at.Flow(jobs, {"post": ["prep", "main"]})
print(json.dumps([{"order": f.order(), "total": round(f.total_output(), 9)}], sort_keys=True))
