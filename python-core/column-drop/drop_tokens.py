def drop_tokens(width: int, height: int, moves: list[tuple[int, str]]) -> list[str]:
    matrix = [['.'] * width for _ in range(height)]
    for move in moves:
        if not (move[0] >= width or move[0] < 0):
            for i in range(1, height + 1):
                if matrix[-i][move[0]] == '.':
                    matrix[-i][move[0]] = move[1]
                    break
    return [''.join(row) for row in matrix]


if __name__ == "__main__":
    print(drop_tokens(4, 3, [(1, "x"), (2, "o"), (1, "x")]))
    print(drop_tokens(2, 2, [(0, "a"), (0, "b"), (0, "c"), (5, "d")]))
    print(drop_tokens(3, 0, [(1, "z")]))
