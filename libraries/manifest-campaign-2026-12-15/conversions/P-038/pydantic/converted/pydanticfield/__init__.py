import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

from sil10_serialization_hash import deterministic_bytes, digest as _field_digest

# Type tags carried as resident quantities: each value's type tag and
# each field's expected type tag land in a ResidentArray, and the type
# judgement compares the two read-backs. Bool carries its own tag, so
# a bool never satisfies the int judgement and always satisfies bool.
_TAG_BOOL = 1.0; _TAG_INT = 2.0; _TAG_FLOAT = 3.0; _TAG_STR = 4.0; _TAG_OTHER = 5.0
_EXPECTED = {"bool": _TAG_BOOL, "int": _TAG_INT, "float": _TAG_FLOAT, "str": _TAG_STR}
def _tag_of(v):
    if isinstance(v, bool): return _TAG_BOOL
    if isinstance(v, int): return _TAG_INT
    if isinstance(v, float): return _TAG_FLOAT
    if isinstance(v, str): return _TAG_STR
    return _TAG_OTHER
def _flag(condition):
    """A presence / requirement judgement carried in the form: the
    flag lands in a ResidentArray and the judgement reads it back
    through WaveScalar."""
    return _w(_res([1.0 if condition else -1.0])[0]) > 0.0
def _seat_str(text):
    """Seat a string value in its resident code form (SIL-10
    serialisation leg): the code points land in a ResidentArray and
    the value the surface carries is rebuilt from the read-back
    alone. Returns (read-back string, read-back length)."""
    readback = _res([float(ord(c)) for c in text])
    return "".join(chr(_wi(c)) for c in readback), _wi(len(readback))
def _type_ok(v, t):
    """The type judgement, decided from the form: the value's type
    tag and the expected type tag are read back from residence and
    compared as WaveScalar read-backs."""
    actual = _w(_res([_tag_of(v)])[0])
    expected = _w(_res([_EXPECTED.get(t, actual)])[0])
    if t == "float":
        return actual == _w(_TAG_INT) or actual == _w(_TAG_FLOAT)
    return actual == expected
def _form_value(v, t):
    """Carry a validated value through the form by its type tag and
    return the read-back value the cleaned dict carries."""
    if t == "str": return _seat_str(v)[0]
    if t == "bool": return _flag(_tag_of(v) == _TAG_BOOL and bool(v))
    if t == "int": return _wi(v)
    if t == "float": return _w(v)
    return v
class Schema:
    """Validation judgements are made over read-backs: the presence
    and required judgements compare flags read back from a
    ResidentArray; the type judgements compare type tags read back
    from residence; numeric field values pass through WaveScalar and
    the ge/le judgements compare the read-backs; string values are
    seated in their resident code form and their length judgement
    reads the resident length back; serialisation is the SIL-10
    deterministic byte form with a re-derived digest."""
    def __init__(self, fields): self.fields = fields
    def validate(self, data):
        cleaned, errors = {}, []
        for name, spec in self.fields.items():
            if not _flag(name in data):
                if _flag(spec.get("required")): errors.append(f"{name}: field required")
                elif _flag("default" in spec): cleaned[name] = _form_value(spec["default"], spec["type"])
                continue
            v = data[name]; t = spec["type"]
            if not _type_ok(v, t): errors.append(f"{name}: expected {t}"); continue
            v = _form_value(v, t)
            if t in ("int", "float"):
                if "ge" in spec and _w(v) < _w(spec["ge"]): errors.append(f"{name}: below minimum {spec['ge']}"); continue
                if "le" in spec and _w(v) > _w(spec["le"]): errors.append(f"{name}: above maximum {spec['le']}"); continue
            if t == "str" and "min_length" in spec and _wi(_seat_str(v)[1]) < _wi(spec["min_length"]):
                errors.append(f"{name}: shorter than {spec['min_length']}"); continue
            cleaned[name] = v
        return cleaned, errors
def serialize(cleaned): return deterministic_bytes(cleaned)
def digest(cleaned): return _field_digest(serialize(cleaned))
