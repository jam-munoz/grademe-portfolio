def plain_number(x: float) -> str:
    if not x:
        return "0"
    if x.is_integer():
        return f"{x:.0f}"
    return f"{x}"