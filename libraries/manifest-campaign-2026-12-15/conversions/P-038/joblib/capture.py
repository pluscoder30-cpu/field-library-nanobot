import json
import joblibfield as jf
c = jf.MemoryCache()
rows = []
for x in (2.0, 4.0, 2.0):
    v, hit = jf.cached_call(c, "square", x)
    rows.append({"x": x, "value": v, "hit": hit})
out = {"key_len": len(jf.cache_key((1.0, 2.0))),
       "key_stable": jf.cache_key((1.0, 2.0)) == jf.cache_key((1.0, 2.0)),
       "key_sensitive": jf.cache_key((1.0, 2.0)) != jf.cache_key((1.0, 3.0)),
       "map": jf.parallel_map("square", [1.0, 2.0, 3.0, 4.0]), "calls": rows}
print(json.dumps(out, sort_keys=True))
