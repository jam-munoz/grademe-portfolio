def queue_up(name: str, line: list[str] = None) -> list[str]:
    if line is None:
        line = [name]
    else:
        line.append(name)
    return line