def charge_label(percent: int | float) -> str:
    if percent < 0 or percent > 100:
        return 'invalid'
    elif not percent:
        return 'empty'
    elif percent <= 15:
        return 'low'
    elif percent < 80:
        return 'ok'
    elif percent < 100:
        return 'high'
    return 'full'
