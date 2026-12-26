def common_elements(first: list[int], second: list[int]) -> list[int]:
    second_values = set(second)
    return list(dict.fromkeys(value for value in first if value in second_values))


if __name__ == "__main__":
    print(common_elements([1, 2, 2, 3, 4], [2, 4, 5]))
