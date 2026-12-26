def loose_anagram(left: str, right: str) -> bool:
    return sorted(left.replace(" ", "").casefold()) == sorted(right.replace(" ", "").casefold()
)