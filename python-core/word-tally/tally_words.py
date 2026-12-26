def tally_words(text: str) -> dict[str, int]:
    lst = text.split()
    out = dict()
    for word in lst:
        out.setdefault(word, 0)
        out[word] += 1
    return out
            