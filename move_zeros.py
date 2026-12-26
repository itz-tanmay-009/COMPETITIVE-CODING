def move_zeros_to_end(values: list[int]) -> list[int]:
    non_zero = [value for value in values if value != 0]
    zero_count = len(values) - len(non_zero)
    return non_zero + [0] * zero_count


if __name__ == "__main__":
    print(move_zeros_to_end([0, 1, 0, 3, 12]))
