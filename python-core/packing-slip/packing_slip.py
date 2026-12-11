def packing_slip(name1: str, qty1: int, name2: str, qty2: int, name3: str, qty3: int) -> None:
    names = [name1, name2, name3, "Total"]
    quantities = [qty1, qty2, qty3, qty1 + qty2 + qty3]
    length = max(len(word) for word in names)
    digits = len(str(quantities[-1]))
    
    for name, qty in zip(names, quantities):
        print(name.ljust(length), str(qty).rjust(digits))