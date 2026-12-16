"""Logging and configuration at application boundaries.

Libraries create named loggers; the application configures handlers.
Levels filter events (DEBUG, INFO, WARNING, ERROR, CRITICAL).
Use lazy %-style logging arguments. Avoid sensitive data in messages.
Configuration precedence should be explicit; validate values early.
"""
import io
import json
import logging
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    timeout: int
    log_level: str

def read_settings(env):
    timeout = int(env.get("APP_TIMEOUT", "5"))
    level = env.get("APP_LOG_LEVEL", "INFO").upper()
    if timeout < 1 or level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ValueError("Invalid application configuration")
    return Settings(timeout, level)

class JsonFormatter(logging.Formatter):
    def format(self, record):
        output = {"level": record.levelname, "logger": record.name,
                  "message": record.getMessage()}
        if record.exc_info:
            output["exception"] = self.formatException(record.exc_info)
        return json.dumps(output)

def main():
    settings = read_settings({"APP_TIMEOUT":"3"})
    assert settings == Settings(3,"INFO")
    stream = io.StringIO()
    logger = logging.getLogger("mpython.reference")
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonFormatter())
    original_level, original_propagate = logger.level, logger.propagate
    logger.setLevel(settings.log_level)
    logger.propagate = False
    logger.addHandler(handler)
    try:
        logger.debug("hidden")
        logger.info("Processed %d records", 2)
        try:
            raise ValueError("example error")
        except ValueError:
            logger.exception("Processing failed")
        events = [json.loads(line) for line in stream.getvalue().splitlines()]
        assert len(events) == 2
        assert events[0]["message"] == "Processed 2 records"
        assert events[1]["level"] == "ERROR"
        assert "ValueError" in events[1]["exception"]
    finally:
        logger.removeHandler(handler)
        handler.close()
        logger.setLevel(original_level)
        logger.propagate = original_propagate
    print("Logging and configuration: checks passed")

if __name__ == "__main__":
    main()
