def delivery_fee(total: int, distance: int | float, member: bool) -> int:
    if distance > 100:
        return -1
    if total >= 50 or (member and distance <= 30):
        return 0
    if distance > 20:
        return 7
    if member:
        return 0
    return 4
