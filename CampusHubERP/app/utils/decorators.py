import time
from functools import wraps


def log_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function Started:", func.__name__)
        result = func(*args, **kwargs)
        print("Function Completed:", func.__name__)
        return result
    return wrapper


def time_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print("Execution Time:", time.time() - start, "seconds")
        return result
    return wrapper