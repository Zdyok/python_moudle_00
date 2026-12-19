def print_day(day: int) -> None:
    if day > 1:
        print_day(day - 1)
    print(f"Day {day}")


def ft_count_harvest_recursive() -> None:
    day = int(input("Days until harvest: "))
    print_day(day)
    print("Harvest time!")
