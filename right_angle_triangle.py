def main() -> None:
    size = int(input("Enter the size: "))

    if size <= 0:
        print("Size must be a positive integer.")
        return

    for row in range(1, size + 1):
        print("*" * row)


if __name__ == "__main__":
    main()
