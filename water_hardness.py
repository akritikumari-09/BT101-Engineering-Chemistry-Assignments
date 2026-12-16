# Assignment 1: Water hardness by EDTA titration


def get_number(prompt, allow_zero=True):
    """Keep asking until the user enters a valid, non-negative number."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value < 0 or (value == 0 and not allow_zero):
            print("Value must be positive. Try again.")
            continue
        return value


def hardness_category(hardness):
    if hardness <= 60:
        return "Soft"
    elif hardness <= 120:
        return "Moderately hard"
    elif hardness <= 180:
        return "Hard"
    return "Very hard"


def total_hardness():
    sample = get_number("Volume of water sample (mL): ", allow_zero=False)
    edta = get_number("Volume of EDTA consumed (mL): ")
    molarity = get_number("Molarity of EDTA (mol/L): ", allow_zero=False)
    hardness = edta * molarity * 100000 / sample
    print(f"Total hardness = {hardness:.2f} mg/L (ppm) as CaCO3")
    print("Category:", hardness_category(hardness))


def contribution():
    temporary = get_number("Temporary hardness (mg/L as CaCO3): ")
    permanent = get_number("Permanent hardness (mg/L as CaCO3): ")
    total = temporary + permanent
    if total == 0:
        print("Total hardness is zero, so percentages are not defined.")
        return
    print(f"Total hardness = {total:.2f} mg/L")
    print(f"Temporary hardness = {temporary / total * 100:.2f} %")
    print(f"Permanent hardness = {permanent / total * 100:.2f} %")


def main():
    while True:
        print("\n=== WATER HARDNESS ANALYSIS ===")
        print("1. Total hardness from EDTA titration")
        print("2. Temporary and permanent contribution")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            total_hardness()
        elif choice == "2":
            contribution()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
