def sum_multiples_between(lim: int, num: int) -> int:
    if lim == 0:
        return 0
    m = (abs(lim) - 1) // num
    sign = 1 if lim > 0 else -1
    lst = [sign * num * i for i in range(1, m + 1)]
    return sum(lst)