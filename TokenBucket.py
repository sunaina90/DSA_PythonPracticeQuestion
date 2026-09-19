import time
class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.last_refill = time.time()

    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.last_refill = now

    def allow_request(self):
        self._refill()
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

def main():
        bucket = TokenBucket(5, 1)  # Capacity of 5 tokens, refill rate of 1 token per second
        for i in range(5):
            allowed = bucket.allow_request()
            print(f"Request {i+1}: { 'ALLOWED' if allowed else 'THROTTLED'}")

if __name__ == "__main__":
    main()