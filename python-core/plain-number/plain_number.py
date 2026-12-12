def plain_number(x: float) -> str:
    if x.is_integer():
        return str(int(x))
    return f"{x}"
