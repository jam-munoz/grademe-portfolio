def rle_encode(text: str) -> str:
    arr = bytearray(text, 'ascii')
    out = bytearray()
    i = 0
    while i < len(arr):
        c = arr[i]
        out.append(c)
        accumulator = 1
        i += 1
        while i < len(arr) and arr[i] == c:
            accumulator += 1
            i += 1
        if accumulator > 1:
            digits = len(str(accumulator)) - 1
            for j in range(digits):
                tens, accumulator = divmod(accumulator, 10 ** (digits - j))
                out.append(ord(str(tens)))
            out.append(ord(str(accumulator)))
    return out.decode()

def rle_decode(data: str) -> str:
    out = []
    n = 0
    for c in data:
        if c.isdigit():
            n = n * 10 + int(c)
        else:
            if n > 1:
                out.append(out[-1] * (n - 1))
            n = 0
            out.append(c)
    if n > 1:
        out.append(out[-1] * (n - 1))
    return ''.join(out)
