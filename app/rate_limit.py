import time

from app.config import settings

# Simple in-memory per-IP rate limiter. Good enough for a single-process
# deployment of a low-traffic contact form; swap for a Redis-backed limiter
# if you run multiple workers/instances.
_last_submission: dict[str, float] = {}


def is_rate_limited(client_ip: str) -> bool:
    now = time.monotonic()
    last = _last_submission.get(client_ip)
    if last is not None and (now - last) < settings.RATE_LIMIT_SECONDS:
        return True
    _last_submission[client_ip] = now
    return False
