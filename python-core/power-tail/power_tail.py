def power_tail(base: int, exp: int, k: int) -> str:
    return f"{(base ** exp) % (10 ** k):0d}".zfill(k)
