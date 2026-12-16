# Assignment 7: Concentration from the Beer-Lambert law, A = e * c * l


def get_number(prompt, allow_zero=False):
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


def calculate():
    absorbance = get_number("Absorbance (A): ", allow_zero=True)
    epsilon = get_number("Molar absorptivity (L mol^-1 cm^-1): ")
    length = get_number("Path length (cm): ")
    concentration = absorbance / (epsilon * length)
    print(f"Concentration = {concentration:.4e} mol/L")
    print(f"Transmittance = {10 ** (-absorbance) * 100:.2f} %")
    if absorbance > 1.5:
        print("Note: absorbance is high. Dilute the sample and measure again.")


def main():
    while True:
        print("\n=== BEER-LAMBERT CALCULATOR ===")
        print("1. Calculate concentration")
        print("2. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            calculate()
        elif choice == "2":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
