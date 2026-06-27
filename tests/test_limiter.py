import time

from limiter import RateLimiter


def test_initial_tokens():
    """
    The limiter should allow up to 'rate' immediate acquires.
    """
    limiter = RateLimiter(rate=2)

    limiter.acquire()
    limiter.acquire()


def test_refill():
    """
    Tokens should refill after enough time has passed.
    """
    limiter = RateLimiter(rate=1)

    limiter.acquire()

    start = time.monotonic()
    limiter.acquire()  # Should block for about 1 second
    elapsed = time.monotonic() - start

    assert elapsed >= 0.9


def test_multiple_acquires():
    """
    Multiple sequential acquires should respect the rate limit.
    """
    limiter = RateLimiter(rate=3)

    limiter.acquire()
    limiter.acquire()
    limiter.acquire()

    start = time.monotonic()
    limiter.acquire()
    elapsed = time.monotonic() - start

    assert elapsed >= 0.3