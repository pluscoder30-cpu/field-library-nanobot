"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import hashlib, json
def _is_num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
class Schema:
    def __init__(self, fields): self.fields = fields
    def validate(self, data):
        cleaned, errors = {}, []
        for name, spec in self.fields.items():
            if name not in data:
                if spec.get("required"): errors.append(f"{name}: field required")
                elif "default" in spec: cleaned[name] = spec["default"]
                continue
            v = data[name]; t = spec["type"]; ok = True
            if t == "int": ok = isinstance(v, int) and not isinstance(v, bool)
            elif t == "float": ok = _is_num(v)
            elif t == "str": ok = isinstance(v, str)
            elif t == "bool": ok = isinstance(v, bool)
            if not ok: errors.append(f"{name}: expected {t}"); continue
            if t == "float": v = float(v)
            if t in ("int", "float"):
                if "ge" in spec and v < spec["ge"]: errors.append(f"{name}: below minimum {spec['ge']}"); continue
                if "le" in spec and v > spec["le"]: errors.append(f"{name}: above maximum {spec['le']}"); continue
            if t == "str" and "min_length" in spec and len(v) < spec["min_length"]:
                errors.append(f"{name}: shorter than {spec['min_length']}"); continue
            cleaned[name] = v
        return cleaned, errors
def serialize(cleaned):
    return json.dumps(cleaned, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def digest(cleaned): return hashlib.sha256(serialize(cleaned)).hexdigest()
