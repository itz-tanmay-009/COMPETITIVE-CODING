def main() -> None:
    size = int(input("Enter the size: "))

    if size <= 0:
        print("Size must be a positive integer.")
        return

    rows = []

    for row in range(size):
        values = [1]
        for column in range(1, row):
            values.append(rows[row - 1][column - 1] + rows[row - 1][column])
        if row > 0:
            values.append(1)
        rows.append(values)

    width = len(" ".join(map(str, rows[-1])))
    for row in rows:
        print(" ".join(map(str, row)).center(width))


if __name__ == "__main__":
    main()
