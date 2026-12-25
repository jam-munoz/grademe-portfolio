def replace_in_rows(rows: list[list[int]], old: int, new: int) -> list[list[int]]:
    lst = []
    for row in rows:
        r = []
        for n in row:
            if n == old:
                r.append(new)
            else:
                r.append(n)
        lst.append(r)
    return lst