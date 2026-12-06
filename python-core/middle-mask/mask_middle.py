def mask_middle(text: str, keep: int) -> str:
    length = len(text)
    if length < keep * 2:
        return text
    elif keep == 0:
        return '*' * length
    text2 = text[:keep] + '*' * (length - (keep * 2)) + text[-keep:]
    return text2

if __name__ == "__main__":
    test1 = mask_middle("bluebird", 2)
    print(test1)
    test2 = mask_middle("on the go", 1)
    print(test2)
    test3 = mask_middle("owl", 2)
    print(test3)