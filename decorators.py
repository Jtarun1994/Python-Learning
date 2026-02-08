#Logging decorator
print("------------Logging Decorator-------------")
from functools import wraps

def log(func):
    @wraps(func)
    def wrapper(*args, **Kwargs):
        print(f"function {func.__name__} started")
        result = func(*args, **Kwargs)
        print(f"function {func.__name__} ended")
        return result
    return wrapper

@log
def process():
    print("Processing Data")

process()

#Execution time decorator
print("----------Execution time decorator--------------")
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **Kwargs):
        start = time.time()
        result = func(*args, **Kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.2f} second")
        return result
    return wrapper

@timer
def process():
    time.sleep(1)
    print("Processing Data")

process()

#Authorization Decorator
print("-----------------Authorization Decorator----------")

from functools import wraps

user_logged_in = True

def auth_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not user_logged_in:
            print("Access denied")
            return
        return func(*args, **kwargs)
    return wrapper

@auth_required
def secure_process():
    print("Sensitive data processed")

secure_process()

#Retry Decorator
print("----------Retry Decorator------------")

from functools import wraps

def retry(func):
    wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in range(3):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                print(f"Retry {attempt + 1} failed")
        print("All retries failed")
    return wrapper 

@retry
def unstable():
    raise ValueError("Failed")

unstable()

#Validate number
print("----------Input Validator------------")

from functools import wraps

def validate_positive(func):
    wraps(func)
    def wrapper(amount):
        if amount <= 0:
            print("Invalid amount")
            return
        return func(amount)
    return wrapper

@validate_positive
def process(amount):
    print(f"processing amount : {amount}")

process(10)
process(-5)

#Cache Decorator
print("--------------Cache Decorators-----------")

from functools import wraps

def cache(func):
    stored = {}

    wraps(func)
    def wrapper(*args, **kwargs):
        if args in stored:
            print("Returned Cached results")
            return stored[args]
        result = func(*args)
        stored[args] = result
        return result
    return wrapper

@cache
def add(a,b):
    print("calculating..")
    return a + b

print(add(2,3))
print(add(2,3))

#Decorator with arguments
print("--------------Decorator with argument--------------")

from functools import wraps

def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hello")

greet()

#Multiple Decorators
print("----------Multiple Decorator----------")

#from functools import wraps

def A(func):
    def wrapper():
        print("A Before")
        func()
        print("A After")
    return wrapper

def B(func):
    def wrapper():
        print("B Before")
        func()
        print("B After")
    return wrapper

@A
@B
def process():
    print("Process")

process()