def find_index(values: list[int], element: int) -> int:
    try:
        return values.index(element)
    except ValueError:
        return -1


if __name__ == "__main__":
    print(find_index([10, 20, 30, 40], 30))
    print(find_index([10, 20, 30, 40], 50))
