def weave(left: list[str], right: list[str], size: int) -> list[str]:
    l = r = 0
    lst = []
    while l < len(left) and r < len(right):
        for i in range(size):
            try:
                lst.append(left[l])
                l += 1
            except:
                break
        for i in range(size):
            try:
                lst.append(right[r])
                r += 1
            except:
                break
    if l < len(left):
        lst.extend(left[l:])
    if r < len(right):
        lst.extend(right[r:])
    return lst
    
if __name__ == "__main__":
    print(weave(["ant", "bee", "cat", "dog"], ["owl", "pig", "rat"], 2))
    print(weave(["tea"], ["jam", "oat", "fig"], 1))
    print(weave([], ["elm", "yew"], 3))
