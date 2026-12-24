def shift_letters(text: str, amount: int) -> str:
    arr = bytearray(text, 'ascii')
    amount %= 26
    for i, c in enumerate(arr):
        if 0x41 <= c <= 0x5a:
            arr[i] = ((c - 0x41 + amount) % 26) + 0x41
        elif 0x61 <= c <= 0x7a:
            arr[i] = ((c - 0x61 + amount) % 26) + 0x61
    return arr.decode()