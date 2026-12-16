def trend(before: int, after: int, tolerance: int) -> str:
    n = before - after
    if abs(n) <= tolerance:
        return 'flat'
    elif n > tolerance:
        return 'down'
    return 'up'