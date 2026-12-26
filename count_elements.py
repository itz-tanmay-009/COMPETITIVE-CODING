from collections import Counter


def count_elements(values: list[int]) -> dict[int, int]:
    return dict(Counter(values))


if __name__ == "__main__":
    print(count_elements([1, 2, 2, 3, 1, 1]))
