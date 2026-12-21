def steps_right(start: int, end: int, width: int) -> int:
    if start <= end:
        return end - start
    return width - start + end

def steps_left(start: int, end: int, width: int) -> int:
    if start >= end:
        return start - end
    return width - end + start

def row_slide(start: int, end: int, width: int) -> int:
    r = steps_right(start, end, width)
    l = steps_left(start, end, width)
    return r if r < l else l 