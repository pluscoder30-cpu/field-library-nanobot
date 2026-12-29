
import json, pydanticfield as m
S = m.Schema({"name": {"type": "str", "required": True, "min_length": 2},
              "dose": {"type": "float", "required": True, "ge": 0.5, "le": 10.0},
              "count": {"type": "int", "default": 1}, "active": {"type": "bool", "default": True}})
c, e = S.validate({"name": "ab", "dose": 2.5})
bad, be = S.validate({"dose": "high"})
out = {"cleaned": c, "errors": e, "bad_errors": be, "digest": m.digest(c), "bytes": m.serialize(c).decode()}
print(json.dumps(out, sort_keys=True))
