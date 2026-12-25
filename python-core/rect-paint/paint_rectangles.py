def paint_rectangles(width: int, height: int, rectangles: list[tuple[int, int, int, int, str]]) -> list[str]:
    matrix = [['.'] * width for _ in range(height)]
    
    for r in rectangles:
        for y in range(max(r[1], 0), min((r[3] + r[1]), height)):
            for x in range(max(r[0], 0), min((r[2] + r[0]), width)):
                matrix[y][x] = r[4]
    return [''.join(r) for r in matrix]
