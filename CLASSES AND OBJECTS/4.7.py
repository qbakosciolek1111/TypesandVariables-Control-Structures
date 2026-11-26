from statistics_class import Statistics


def main():
    stats = Statistics()

    count = int(input("How many numbers? "))
    for i in range(count):
        number = float(input(f"Number {i + 1}: "))
        stats.add_number(number)

    stats.display_numbers()
    stats.print_statistics()

if __name__ == "__main__":
    main()