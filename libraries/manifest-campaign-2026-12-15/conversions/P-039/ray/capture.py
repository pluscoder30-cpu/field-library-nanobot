import json, rayfield as m
rt = m.Runtime(); rt.remote("square", lambda x: x*x)
oid = rt.put([1.0, 2.0]); t = rt.submit("square", 4.0)
out = {"stored": rt.get(oid), "result": rt.get_result(t), "order_len": len(rt.execution_order())}
print(json.dumps(out, sort_keys=True))
