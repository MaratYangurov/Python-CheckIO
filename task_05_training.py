import time
from contextlib import contextmanager

@contextmanager
def time_block():
    start_time = time.time()
    try:
        yield
    finally:
        end_time = time.time()
        delta = end_time - start_time
        print(f"Время выполнения: примерно {delta:.1f} сек.")


with time_block():
    time.sleep(1)
