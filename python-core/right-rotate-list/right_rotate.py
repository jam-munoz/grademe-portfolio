def rotate_right(values: list[int], steps: int) -> list[int]:
    if not values:
        return []
    steps %= len(values)
    return values[-steps:] + values[:-steps]
