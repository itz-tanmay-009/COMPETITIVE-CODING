def main() -> None:
    raw_values = input("Enter integers separated by commas: ")
    values = [int(value.strip()) for value in raw_values.split(",") if value.strip()]

    print("Sum:", sum(values))


if __name__ == "__main__":
    main()
