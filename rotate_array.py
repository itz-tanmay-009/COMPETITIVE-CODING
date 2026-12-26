def rotate_array(values: list[int], k: int) -> list[int]:
    if not values:
        return []

    k %= len(values)
    return values[-k:] + values[:-k] if k else values.copy()


if __name__ == "__main__":
    print(rotate_array([1, 2, 3, 4, 5], 2))
