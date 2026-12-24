def zigzag_letters(text: str) -> str:
    arr = bytearray(text.casefold(), "ascii")
    lower = True
    for i, c in enumerate(arr):
        if 0x41 <= c <= 0x5a or 0x61 <= c <= 0x7a:
            if not lower:
                arr[i] = c - 32
                lower = True
            else:
                lower = False
    return arr.decode()