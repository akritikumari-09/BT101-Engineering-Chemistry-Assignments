# Assignment 8: Functional group identification from IR wavenumber

# (lowest, highest, functional group)
RANGES = [
    (3200, 3600, "O-H (alcohol / phenol)"),
    (3300, 3500, "N-H (amine / amide)"),
    (2850, 3000, "C-H (alkane)"),
    (2210, 2260, "C#N triple bond (nitrile)"),
    (2100, 2200, "C#C triple bond (alkyne)"),
    (1650, 1750, "C=O (carbonyl)"),
    (1620, 1680, "C=C (alkene)"),
    (1000, 1300, "C-O (alcohol / ether / ester)"),
]


def identify(wavenumber):
    return [group for low, high, group in RANGES if low <= wavenumber <= high]


def read_peak():
    try:
        peak = float(input("Enter IR peak (cm^-1): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    if not 400 <= peak <= 4000:
        print("Enter a value in the mid-IR range, 400 to 4000 cm^-1.")
        return
    matches = identify(peak)
    if not matches:
        print("No matching functional group in this table.")
        return
    print("Probable functional group(s):")
    for group in matches:
        print("  -", group)


def show_table():
    print(f"\n{'Range (cm^-1)':<16}Functional group")
    for low, high, group in RANGES:
        print(f"{f'{low}-{high}':<16}{group}")


def main():
    while True:
        print("\n=== IR FUNCTIONAL GROUP IDENTIFIER ===")
        print("1. Identify a peak")
        print("2. Show reference table")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            read_peak()
        elif choice == "2":
            show_table()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
