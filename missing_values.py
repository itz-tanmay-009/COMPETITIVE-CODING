def find_missing_values(values: list[int], n: int) -> list[int]:
    present = set(values)
    return [value for value in range(1, n + 1) if value not in present]


if __name__ == "__main__":
    print(find_missing_values([1, 2, 4, 6], 6))
