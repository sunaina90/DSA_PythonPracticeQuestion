import time
import random

def exponential_backoff(max_retries=5, base_delay=0.1, max_delay=2.0):
    def decorator(func):
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempt += 1
                    if attempt == max_retries:
                        raise
                    delay = min(max_delay, base_delay* (2 **(attempt -1)))
                    delay += random.uniform(0, delay * 0.1)  # Adding jitter
                    print(f"Attempt {attempt} failed ({e}); retrying in {delay: .2f}s")
                    time.sleep(delay)
        return wrapper
    return decorator

call_count = 0

@exponential_backoff(max_retries=5, base_delay=0.1)
def flaky_api_call():
    global call_count
    call_count += 1
    if call_count <3:
        raise ConnectionError("simulated network failure")
    return "200 OK"

def main():
    result = flaky_api_call()
    print(f"Final result: {result}")

if __name__ == "__main__":
    main()