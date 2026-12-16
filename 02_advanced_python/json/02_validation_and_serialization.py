"""JSON boundaries: syntax is not schema validation.

JSON supports objects, arrays, strings, numbers, booleans and null.
Python tuples round-trip as lists; object keys become strings.
Reject invalid structure explicitly. Do not deserialize untrusted
pickle data; JSON is data, not arbitrary Python object execution.
"""
import json
from datetime import date

def reject_constant(value):
    raise ValueError("nonstandard JSON constant: " + value)

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key: " + key)
        result[key] = value
    return result

def parse_user(text):
    data = json.loads(text, parse_constant=reject_constant,
                      object_pairs_hook=unique_object)
    if not isinstance(data, dict) or set(data) != {"name", "age"}:
        raise ValueError("expected name and age")
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("invalid name")
    if type(data["age"]) is not int or data["age"] < 0:
        raise ValueError("invalid age")
    return data

assert parse_user('{"name":"Asha","age":20}')["age"] == 20
for invalid in ('[]', '{"name":"A","age":true}', '{"name":"A","age":NaN}',
                '{"name":"A","age":1,"age":2}'):
    try:
        parse_user(invalid)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid JSON data accepted")
assert json.loads(json.dumps((1, 2))) == [1, 2]
assert json.loads(json.dumps({1: "a"})) == {"1": "a"}
assert json.dumps({"day": date(2025, 1, 1).isoformat()}, allow_nan=False)
print("JSON validation: checks passed")
