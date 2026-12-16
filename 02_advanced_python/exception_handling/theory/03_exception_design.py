"""Exception hierarchy, chaining and recovery.

Catch specific expected exceptions, not every BaseException.
Exception is the usual application-error base; KeyboardInterrupt
and SystemExit are outside it. else runs only if try succeeds;
finally runs during ordinary unwinding. Avoid return in finally
because it can suppress an earlier return or exception.
"""
class ConfigError(Exception):
    pass

def port_from_text(text):
    try:
        port = int(text)
    except ValueError as error:
        raise ConfigError("port must be an integer") from error
    if not 1 <= port <= 65535:
        raise ConfigError("port out of range")
    return port

assert port_from_text("8080") == 8080
try:
    port_from_text("bad")
except ConfigError as error:
    assert isinstance(error.__cause__, ValueError)
else:
    raise AssertionError("invalid input accepted")

events = []
try:
    events.append("try")
except ValueError:
    events.append("except")
else:
    events.append("else")
finally:
    events.append("finally")
assert events == ["try", "else", "finally"]

# Retry only transient errors and bounded, appropriate operations.
# Invalid configuration is permanent until fixed: fail fast.
def bounded_retry(operation, attempts=3):
    if attempts < 1:
        raise ValueError("attempts must be positive")
    for index in range(attempts):
        try:
            return operation()
        except TimeoutError:
            if index == attempts - 1:
                raise

calls = []
def transient():
    calls.append(1)
    if len(calls) < 2:
        raise TimeoutError("simulated")
    return "ok"

assert bounded_retry(transient) == "ok" and len(calls) == 2
print("Exception design: checks passed")
