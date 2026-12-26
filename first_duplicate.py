from typing import Optional


def first_duplicate(values: list[int]) -> Optional[int]:
    seen: set[int] = set()

    for value in values:
        if value in seen:
            return value
        seen.add(value)

    return None


if __name__ == "__main__":
    print(first_duplicate([3, 1, 4, 2, 1, 3]))
