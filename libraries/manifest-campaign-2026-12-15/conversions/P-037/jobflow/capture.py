
import json, jobflowfield as m
f = m.Flow([m.Job("b", "square", ["a"]), m.Job("a", "add", ["x", "y"]), m.Job("c", "mul", ["b", "a"])])
out={"order": f.order(), "store": m.run_flow(f, {"x": 2.0, "y": 3.0}),
     "out_c": m.flow_output(f, {"x": 2.0, "y": 3.0}, "c")}
print(json.dumps(out, sort_keys=True))
