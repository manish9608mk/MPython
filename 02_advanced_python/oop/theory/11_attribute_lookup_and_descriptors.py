"""Attribute resolution and descriptors.

For ordinary instance lookup: data descriptor, instance dictionary,
non-data descriptor/class attribute, then __getattr__ if lookup fails.
A descriptor defines __get__, __set__ or __delete__; __set__ or
__delete__ makes it a data descriptor. Methods are non-data descriptors.
__getattribute__ intercepts normal lookup; avoid recursive self access.
"""
class Nonnegative:
    def __set_name__(self, owner, name):
        self.name = "_" + name
    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return getattr(instance, self.name)
    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("negative value")
        setattr(instance, self.name, value)

class Item:
    quantity = Nonnegative()
    category = "general"
    def __init__(self, quantity):
        self.quantity = quantity
    def describe(self):
        return self.quantity
    def __getattr__(self, name):
        if name == "label":
            return "unlabelled"
        raise AttributeError(name)

item = Item(3)
item.__dict__["quantity"] = 99
assert item.quantity == 3  # data descriptor wins
item.category = "book"
assert Item.category == "general" and item.category == "book"
assert item.describe() == Item.describe(item)
assert item.label == "unlabelled"
try:
    item.quantity = -1
except ValueError:
    pass
else:
    raise AssertionError("negative quantity accepted")
assert not hasattr(item, "unknown")
print("Attribute lookup and descriptors: checks passed")
