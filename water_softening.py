# Assignment 2: Lime-Soda requirement and softening methods

# name, molar mass (g/mol), lime factor, soda factor
SALTS = [
    ("Ca(HCO3)2", 162, 1, 0),
    ("Mg(HCO3)2", 146, 2, 0),
    ("CaCl2", 111, 0, 1),
    ("CaSO4", 136, 0, 1),
    ("MgCl2", 95, 1, 1),
    ("MgSO4", 120, 1, 1),
]

METHODS = {
    "1": ("Lime-Soda process",
          "Lime Ca(OH)2 and soda Na2CO3 convert soluble hardness salts into "
          "insoluble CaCO3 and Mg(OH)2, which are filtered off.",
          "Cheap; suits large volumes; raises pH, which reduces corrosion."),
    "2": ("Zeolite process",
          "Sodium zeolite (Na2Ze) exchanges its Na+ for Ca2+ and Mg2+. "
          "It is regenerated with 10% NaCl solution.",
          "Residual hardness about 10 ppm; compact; no sludge."),
    "3": ("Ion Exchange process",
          "A cation resin swaps cations for H+ and an anion resin swaps "
          "anions for OH-. The resins are regenerated with acid and alkali.",
          "Gives demineralised water (about 2 ppm); handles acidic or alkaline water."),
}


def get_number(prompt, allow_zero=True):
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


def calculate_chemicals():
    volume = get_number("Volume of water to be treated (litres): ", allow_zero=False)
    print("Enter each salt in mg/L (enter 0 if absent).")
    lime_eq = 0.0
    soda_eq = 0.0
    for name, molar_mass, lime_factor, soda_factor in SALTS:
        amount = get_number(f"  {name}: ")
        caco3 = amount * 100 / molar_mass      # CaCO3 equivalent
        lime_eq += lime_factor * caco3
        soda_eq += soda_factor * caco3
    lime_kg = 74 / 100 * lime_eq * volume / 1_000_000
    soda_kg = 106 / 100 * soda_eq * volume / 1_000_000
    print(f"Lime required  Ca(OH)2 = {lime_kg:.3f} kg")
    print(f"Soda required  Na2CO3  = {soda_kg:.3f} kg")
    print(f"Total chemicals        = {lime_kg + soda_kg:.3f} kg")


def show_method(key):
    name, principle, advantages = METHODS[key]
    print(f"\n{name}")
    print("Principle :", principle)
    print("Advantages:", advantages)


def compare_methods():
    print("\n1. Lime-Soda  2. Zeolite  3. Ion Exchange  4. Compare all")
    choice = input("Select a method: ").strip()
    if choice == "4":
        for key in METHODS:
            show_method(key)
    elif choice in METHODS:
        show_method(choice)
    else:
        print("Invalid choice.")


def main():
    while True:
        print("\n=== WATER SOFTENING ===")
        print("1. Lime-Soda chemical requirement")
        print("2. Explain / compare softening methods")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            calculate_chemicals()
        elif choice == "2":
            compare_methods()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
