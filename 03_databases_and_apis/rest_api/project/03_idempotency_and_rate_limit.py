"""Pure Python models of API idempotency and rate limiting.

Not a production API, authentication layer or distributed implementation.
A real server must persist idempotency records transactionally with the
operation, scope keys by authenticated caller, and coordinate concurrency.
"""
from collections import deque
from copy import deepcopy

class ConflictError(Exception):
    pass

class OrderService:
    def __init__(self):
        self.records = {}
        self.orders = []

    def create(self, caller, key, product, quantity):
        if not caller or not key or not product or type(quantity) is not int or quantity < 1:
            raise ValueError("Invalid request")
        scoped_key = (caller,key)
        fingerprint = (product,quantity)
        if scoped_key in self.records:
            previous, response = self.records[scoped_key]
            if previous != fingerprint:
                raise ConflictError("Idempotency key reused for different request")
            return deepcopy(response)
        order = {"id":len(self.orders)+1,"product":product,"quantity":quantity}
        self.orders.append(order)
        self.records[scoped_key] = (fingerprint,deepcopy(order))
        return deepcopy(order)

class SlidingWindow:
    """Single-process rolling window with caller-supplied monotonic time."""
    def __init__(self, limit, seconds):
        if limit < 1 or seconds <= 0:
            raise ValueError("Positive limits required")
        self.limit, self.seconds = limit, seconds
        self.events = deque()
        self.last = None

    def allow(self, now):
        if self.last is not None and now < self.last:
            raise ValueError("Time must not move backward")
        self.last = now
        while self.events and self.events[0] <= now-self.seconds:
            self.events.popleft()
        if len(self.events) >= self.limit:
            return False
        self.events.append(now)
        return True

if __name__ == "__main__":
    service = OrderService()
    first = service.create("A","req-1","book",2)
    first["quantity"] = 99
    assert service.create("A","req-1","book",2)["quantity"] == 2
    assert len(service.orders) == 1
    try:
        service.create("A","req-1","book",3)
    except ConflictError:
        pass
    else:
        raise AssertionError("Conflicting key accepted")
    assert service.create("B","req-1","book",3)["id"] == 2
    window = SlidingWindow(2,10)
    assert window.allow(0) and window.allow(1)
    assert not window.allow(2)
    assert window.allow(10)
    print("Idempotency and rate-limit models: checks passed")
