def main() -> None:
    size = int(input("Enter the size: "))

    if size <= 0:
        print("Size must be a positive integer.")
        return

    for row in range(1, size + 1):
        print("*" * row + " " * (2 * (size - row)) + "*" * row)

    for row in range(size - 1, 0, -1):
        print("*" * row + " " * (2 * (size - row)) + "*" * row)


if __name__ == "__main__":
    main()
