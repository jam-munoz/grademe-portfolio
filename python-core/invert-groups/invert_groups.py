def invert_groups(mapping: dict[str, int]) -> dict[int, list[str]]:
    inverted = {}
    for key in mapping:
        inverted.setdefault(mapping[key], [])
        inverted[mapping[key]].append(key)
    return inverted
