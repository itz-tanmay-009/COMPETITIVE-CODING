def main() -> None:
    size = int(input("Enter the size: "))

    if size <= 0:
        print("Size must be a positive integer.")
        return

    if size == 1:
        print("*")
        return

    print("*" * size)
    for _ in range(size - 2):
        print("*" + " " * (size - 2) + "*")
    print("*" * size)


if __name__ == "__main__":
    main()
