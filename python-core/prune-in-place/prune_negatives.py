def prune_negatives(values: list[int]) -> None:
    values[:] = [n for n in values if n >= 0]