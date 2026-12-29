
import pydanticfield as m
SCHEMA = m.Schema({"name": {"type": "str", "required": True, "min_length": 2},
                   "dose": {"type": "float", "required": True, "ge": 0.5, "le": 10.0},
                   "count": {"type": "int", "default": 1},
                   "active": {"type": "bool", "default": True}})
def test_valid_with_defaults():
    c, e = SCHEMA.validate({"name": "ab", "dose": 2.5})
    assert e == [] and c == {"name": "ab", "dose": 2.5, "count": 1, "active": True}
def test_missing_required():
    c, e = SCHEMA.validate({"dose": 2.5}); assert e == ["name: field required"]
def test_wrong_type():
    c, e = SCHEMA.validate({"name": "ab", "dose": "high"}); assert e == ["dose: expected float"]
    c, e = SCHEMA.validate({"name": "ab", "dose": 2.5, "count": True}); assert e == ["count: expected int"]
def test_constraints():
    c, e = SCHEMA.validate({"name": "ab", "dose": 0.25}); assert e == ["dose: below minimum 0.5"]
    c, e = SCHEMA.validate({"name": "a", "dose": 2.5}); assert e == ["name: shorter than 2"]
def test_serialize_digest_stable():
    c, _ = SCHEMA.validate({"name": "ab", "dose": 2.5})
    assert m.digest(c) == m.digest(dict(reversed(list(c.items()))))
    assert m.serialize(c) == b'{"active":true,"count":1,"dose":2.5,"name":"ab"}'
