def packs_needed(guests: int, per_pack: int) -> int:
    return -(guests // -per_pack)