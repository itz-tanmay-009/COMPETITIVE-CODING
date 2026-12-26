def main() -> None:
    raw_values = input("Enter integers separated by commas: ")
    values = [int(value.strip()) for value in raw_values.split(",") if value.strip()]

    even_count = sum(value % 2 == 0 for value in values)
    odd_count = len(values) - even_count

    print("Even numbers:", even_count)
    print("Odd numbers:", odd_count)


if __name__ == "__main__":
    main()
