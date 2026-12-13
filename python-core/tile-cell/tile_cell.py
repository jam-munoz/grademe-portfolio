def tile_cell(x: int, size: int, origin: int) -> tuple[int, int]:
    delta = x - origin
    offset = delta % size

    if delta >= 0:
        tile = delta // size + 1
    else:
        tile = delta // size

    return tile, offset