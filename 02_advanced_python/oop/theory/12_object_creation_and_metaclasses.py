"""Object construction and class creation.

__new__ creates/returns the instance; __init__ initializes it.
If __new__ returns an unrelated object, the intended __init__ is skipped.
A metaclass is the class of a class; type is the usual metaclass.
Prefer class decorators or __init_subclass__ for simpler customization.
"""
class PositiveInt(int):
    def __new__(cls, value):
        if value < 0:
            raise ValueError("nonnegative value required")
        return super().__new__(cls, value)

assert PositiveInt(4) == 4
assert isinstance(PositiveInt(4), PositiveInt)

class Registry:
    subclasses = []
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Registry.subclasses.append(cls)

class Reader(Registry):
    pass

assert Reader in Registry.subclasses

class RequireName(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        if "label" not in namespace:
            raise TypeError("class must define label")
        return super().__new__(mcls, name, bases, namespace, **kwargs)

class Job(metaclass=RequireName):
    label = "report"

assert type(Job) is RequireName
assert type(Job()) is Job
try:
    class Invalid(metaclass=RequireName):
        pass
except TypeError:
    pass
else:
    raise AssertionError("class validation failed")
print("Object creation and metaclasses: checks passed")
