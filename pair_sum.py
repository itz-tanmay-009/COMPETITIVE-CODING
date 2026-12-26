from typing import Optional


def find_pair(values: list[int], target: int) -> Optional[tuple[int, int]]:
    seen: set[int] = set()

    for value in values:
        needed = target - value
        if needed in seen:
            return needed, value
        seen.add(value)

    return None


if __name__ == "__main__":
    print(find_pair([2, 7, 11, 15], 9))
