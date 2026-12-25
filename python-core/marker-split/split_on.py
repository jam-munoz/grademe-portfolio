def split_on(values: list[int], marker: int) -> list[list[int]]:
    if not values:
        return [[]]
    lst = []
    nums = []
    for n in values:
        if n == marker:
            lst.append(nums)
            nums = []
        else:
            nums.append(n)
    if nums or values[-1] == marker:
        lst.append(nums)
    return lst
