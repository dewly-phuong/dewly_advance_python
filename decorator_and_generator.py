import time

# Tạo decorator log thời gian chạy function
def log_runtime(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Elapsed time: {end - start} seconds")
        return result

    return wrapper

# Generator Fibonacci
@log_runtime
def generator_fibonacci(n: int):
    a, b = 1, 1
    i = 0
    while i < n:
        yield a
        a, b = b, a + b
        i+=1


@log_runtime
def list_fibonacci(n: int):
    fib = []
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
        fib.append(a)
    return fib

print("Test for list_fibonacci")
for i in list_fibonacci(10):
    print(i)

print("Test for generator_fibonacci")
for i in generator_fibonacci(10):
    print(i)

### Sau khi chay test, nhan thay rang toc do cua generator nhanh hon list.

# Generator đọc file từng dòng
@log_runtime
def generator_read_file(filename):
    with open(filename) as f:
        lines = f.readlines()
    i = 0
    while i < len(lines):
        yield lines[i]
        i+=1

for line in generator_read_file("employee.csv"):
    print(line)