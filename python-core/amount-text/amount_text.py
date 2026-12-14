def amount_text(amount: int, places: int) -> str:
    if places < 1:
        return f"{amount}"
    k = 10 ** places
    if amount < 0:
        amount = -amount
        return f'-{f'{amount // k}.'}{f'{amount % k}'.zfill(places)}'
    return f'{f'{amount // k}.'}{f'{amount % k}'.zfill(places)}'

if __name__ == "__main__":
    print(amount_text(1337, 2))  #'13.37'
    print(amount_text(-5, 2))    #'-0.05'
    print(amount_text(-2500, 0)) #'-2500'
    print(amount_text(0, 3))     #'0.000'