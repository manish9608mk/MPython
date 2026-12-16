"""Instance, class and static methods; validated properties.

Instance methods receive self. Class methods receive the actual class
(cls), including subclasses, and suit alternative constructors.
Static methods receive neither automatically. Properties expose a
computed or validated attribute without requiring a method call.
"""
class Product:
    def __init__(self, name, price_cents):
        self.name = name
        self.price_cents = price_cents

    @classmethod
    def from_text(cls, text):
        name, amount = text.split(":", 1)
        return cls(name, int(amount))

    @staticmethod
    def valid_price(value):
        return type(value) is int and value >= 0

    @property
    def price_cents(self):
        return self._price_cents

    @price_cents.setter
    def price_cents(self, value):
        if not self.valid_price(value):
            raise ValueError("price must be nonnegative integer cents")
        self._price_cents = value

class Book(Product):
    pass

book = Book.from_text("Python:1200")
assert isinstance(book, Book)
assert book.price_cents == 1200
book.price_cents = 1500
try:
    book.price_cents = -1
except ValueError:
    pass
else:
    raise AssertionError("invalid price accepted")
assert book.price_cents == 1500
# _name is a convention; __name uses name mangling, not access security.
print("Class methods and properties: checks passed")
