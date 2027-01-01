def find_word(grid: list[str], word: str) -> list[tuple[int, int, int, int]]:
    if not word or not grid:
        return []
    wordlen = len(word)
    directions = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
    )
    lst = []
    for y, w in enumerate(grid):
        for x, c in enumerate(w):
            if c == word[0]:
                if wordlen == 1:
                    lst.append((y, x, 0, 0))
                else:
                    for drow, dcol in directions:
                        next_y = y
                        next_x = x
                        for i in range(1, wordlen):
                            next_y = next_y + drow
                            next_x = next_x + dcol
                            if not (0 <= next_y < len(grid)):
                                break
                            
                            if not (0 <= next_x < len(grid[next_y])):
                                break
                            
                            if grid[next_y][next_x] != word[i]:
                                break
                            
                            if i == wordlen - 1:
                                lst.append((y, x, drow, dcol))
    # print(lst)
    return lst

if __name__ == "__main__":
    find_word(["net", "ten", "ant"], "ten")