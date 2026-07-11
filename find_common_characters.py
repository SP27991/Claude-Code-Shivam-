from collections import Counter


def find_common_characters(words: list[str]) -> list[str]:
    """Find characters that appear in every string (with minimum frequency)."""
    if not words:
        return []

    # Start with character counts from the first word
    common = Counter(words[0])

    # Intersect with counts from each subsequent word
    for word in words[1:]:
        common &= Counter(word)

    # Expand the counter back into a flat list
    return list(common.elements())


def find_common_unique_characters(words: list[str]) -> set[str]:
    """Find unique characters that appear in every string (no duplicates)."""
    if not words:
        return set()

    result = set(words[0])
    for word in words[1:]:
        result &= set(word)
    return result


if __name__ == "__main__":
    examples = [
        ["bella", "label", "roller"],
        ["cool", "lock", "cook"],
        ["abc", "bcd", "cde"],
        ["aabbcc", "aabc", "abc"],
    ]

    for words in examples:
        common = find_common_characters(words)
        unique = find_common_unique_characters(words)
        print(f"Words   : {words}")
        print(f"Common  : {common}  (sorted: {sorted(common)})")
        print(f"Unique  : {sorted(unique)}")
        print()
