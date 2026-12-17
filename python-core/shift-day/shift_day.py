def isleap(year):
    if (year % 100 != 0 and year % 4 == 0) or year % 400 == 0:
        return True
    return False


def shift_day(year: int, month: int, day: int, step: int) -> tuple[int, int, int] | int:
    if (step != 1 and step != -1) or (month < 1 or month > 12) or day < 1:
        return -1
    m30 = [4, 6, 9, 11]
    if (month in m30 and day > 30) or (month == 2 and day > 29) or (not isleap(year) and month == 2 and day > 28) or (month not in m30 and month != 2 and day > 31):
        return -1
    day += step
    if day == 0:
        month -= 1
        if month == 0:
            month = 12
            year -= 1
            day = 31
        elif month in m30:
            day = 30
        elif month == 2:
            if isleap(year):
                day = 29
            else:
                day = 28
        else:
            day = 31
    if (month in m30 and day > 30) or (month == 2 and day > 29) or (not isleap(year) and month == 2 and day > 28) or (month not in m30 and month != 2 and day > 31):
        day = 1
        month += 1
        if month == 13:
            month = 1
            year += 1
    return (year, month, day)


def main():
    print(isleap(2024))


if __name__ == "__main__":
    main()
