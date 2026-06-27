import threading
import time


class RateLimiter:
    """
    Token Bucket Rate Limiter.

    Allows up to `rate` requests per second.
    Thread-safe for multiple worker threads.
    """

    def __init__(self, rate: int):
        self.rate = rate
        self.tokens = rate
        self.lock = threading.Lock()
        self.last_refill = time.monotonic()

    def _refill(self) -> None:
        """
        Refill tokens based on elapsed time.
        """
        now = time.monotonic()
        elapsed = now - self.last_refill

        new_tokens = int(elapsed * self.rate)

        if new_tokens > 0:
            self.tokens = min(self.rate, self.tokens + new_tokens)
            self.last_refill = now

    def acquire(self) -> None:
        """
        Block until a token is available.
        """
        while True:
            with self.lock:
                self._refill()

                if self.tokens > 0:
                    self.tokens -= 1
                    return

            # Prevent busy waiting
            time.sleep(0.01)