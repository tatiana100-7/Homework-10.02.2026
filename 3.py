def golden_ratio(i):
    def fibonacci(n):
        if n <= 2:
            return 1
        a, b = 1, 1
        for _ in range(2, n):
            a, b = b, a + b
        return b

    fib_i = fibonacci(i)
    fib_i_plus_1 = fibonacci(i + 1)

    result = fib_i_plus_1 / fib_i
    print(result)

if __name__ == "__main__":
    golden_ratio(1)
    golden_ratio(2)
    golden_ratio(4)