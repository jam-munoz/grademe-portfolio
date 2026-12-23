def prime_numbers(n):
    if n < 2:
        return
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i:n+1:i] = b'\x00' * (((n - i*i) // i) + 1)
    for i in range(2, n + 1):
        if sieve[i]:
            yield i


def first_divisor(n: int) -> int:
    gen = prime_numbers(int(n ** 0.5 + 1))
    try:
        while True:
            div = next(gen)
            if n % div == 0:
                return div
    except StopIteration:
        return n