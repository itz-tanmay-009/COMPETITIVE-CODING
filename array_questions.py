from collections import Counter
from typing import Optional


def first_and_second_largest(values: list[int]) -> tuple[Optional[int], Optional[int]]:
    largest: Optional[int] = None
    second_largest: Optional[int] = None

    for value in values:
        if largest is None or value > largest:
            second_largest = largest
            largest = value
        elif value != largest and (second_largest is None or value > second_largest):
            second_largest = value

    return largest, second_largest


def rotate_array(values: list[int], k: int) -> list[int]:
    if not values:
        return []

    k %= len(values)
    return values[-k:] + values[:-k] if k else values.copy()


def find_index(values: list[int], element: int) -> int:
    try:
        return values.index(element)
    except ValueError:
        return -1


def first_duplicate(values: list[int]) -> Optional[int]:
    seen: set[int] = set()

    for value in values:
        if value in seen:
            return value
        seen.add(value)

    return None


def find_pair(values: list[int], target: int) -> Optional[tuple[int, int]]:
    seen: set[int] = set()

    for value in values:
        needed = target - value
        if needed in seen:
            return needed, value
        seen.add(value)

    return None


def move_zeros_to_end(values: list[int]) -> list[int]:
    non_zero = [value for value in values if value != 0]
    zero_count = len(values) - len(non_zero)
    return non_zero + [0] * zero_count


def count_elements(values: list[int]) -> dict[int, int]:
    return dict(Counter(values))


def find_missing_values(values: list[int], n: int) -> list[int]:
    present = set(values)
    return [value for value in range(1, n + 1) if value not in present]


def common_elements(first: list[int], second: list[int]) -> list[int]:
    second_values = set(second)
    return list(dict.fromkeys(value for value in first if value in second_values))


def main() -> None:
    print("1. First and second largest:", first_and_second_largest([10, 40, 20, 40, 30]))
    print("2. Rotate by 2:", rotate_array([1, 2, 3, 4, 5], 2))
    print("3. Index of 30:", find_index([10, 20, 30, 40], 30))
    print("4. First duplicate:", first_duplicate([3, 1, 4, 2, 1, 3]))
    print("5. Pair for target 9:", find_pair([2, 7, 11, 15], 9))
    print("6. Move zeros:", move_zeros_to_end([0, 1, 0, 3, 12]))
    print("7. Element counts:", count_elements([1, 2, 2, 3, 1, 1]))
    print("8. Missing values:", find_missing_values([1, 2, 4, 6], 6))
    print("9. Common elements:", common_elements([1, 2, 2, 3, 4], [2, 4, 5]))


if __name__ == "__main__":
    main()
