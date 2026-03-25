def log_function_call(func):
    def wrapper(a,b):
        print("Result is: ", end="")
        func(a,b)
    return wrapper

@log_function_call
def add(a,b):
    print(a+b)
    
add(1,2)


import time

def time(func):
    def wrapper(a,b):
        start = time.time()
        result = func(a,b)
        end = time.time()
        print(f"[TIMER] {func.__name__} took {end - start:.2f} seconds")
        return result
    return wrapper
@time
def long_task():
    time.sleep(2)
    print("Task finished")
long_task()