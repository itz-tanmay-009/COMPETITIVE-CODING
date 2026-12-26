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


if __name__ == "__main__":
    print(first_and_second_largest([10, 40, 20, 40, 30]))
