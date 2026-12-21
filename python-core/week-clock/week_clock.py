MIN_IN_DAY = 1440
MIN_IN_WEEK = 10080

def week_minute(day: int, hour: int, minute: int, pm: bool) -> int:
    if hour == 12:
        hour = 0
    mins = day * MIN_IN_DAY + hour * 60 + minute
    if pm:
        mins += 720
    return mins


def week_time(total: int) -> tuple[int, int, int, bool]:
    total %= MIN_IN_WEEK
    day, total = divmod(total, MIN_IN_DAY)
    hour, total = divmod(total, 60)
    if hour >= 12:
        hour -= 12
        pm = True
    else:
        pm = False
    if hour == 0:
        hour = 12
    return day, hour, total, pm

def shift_time(day: int, hour: int, minute: int, pm: bool, delta: int) -> tuple[int, int, int, bool]:
    mins = week_minute(day, hour, minute, pm) + delta
    return week_time(mins)
