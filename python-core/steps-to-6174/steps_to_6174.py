def steps_to_6174(n: int) -> int:
    s = str(n).zfill(4)
    if all(c == s[0] for c in str(n).zfill(4)):
        return -1
    steps = 0
    while s != "6174":
        steps += 1
        s = str(int(''.join(sorted(s, reverse=True))) - int(''.join(sorted(s)))).zfill(4)
    return steps