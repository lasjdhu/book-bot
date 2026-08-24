def get_num_words(txt: str) -> int:
    return len(txt.split())


def get_num_characters(txt: str) -> dict[str, int]:
    res: dict[str, int] = {}

    for s in txt:
        s = s.lower()
        if s in res:
            res[s] += 1
        else:
            res[s] = 1

    return res


def sort_on(entry: tuple[str, int]) -> int:
    return entry[1]


def chars_dict_to_sorted_list(characters: dict[str, int]) -> list[tuple[str, int]]:
    res: list[tuple[str, int]] = []

    for entry in characters:
        res.append((entry, characters[entry]))

    return sorted(res, key=sort_on, reverse=True)
