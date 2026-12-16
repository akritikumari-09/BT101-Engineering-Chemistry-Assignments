# Assignment 6: Wavelength to frequency and wavenumber (IR spectroscopy)

C = 2.998e8   # speed of light in m/s


def region(um):
    if 0.78 <= um < 2.5:
        return "Near IR"
    if 2.5 <= um <= 25:
        return "Mid IR"
    if 25 < um <= 1000:
        return "Far IR"
    return "Outside the IR region"


def convert():
    try:
        um = float(input("Enter wavelength in micrometres: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    if um <= 0:
        print("Wavelength must be greater than zero.")
        return
    frequency = C / (um * 1e-6)     # Hz
    wavenumber = 1e4 / um           # cm^-1  (1 cm = 10^4 micrometres)
    print(f"Frequency  = {frequency:.4e} Hz")
    print(f"Wavenumber = {wavenumber:.2f} cm^-1")
    print("Region     =", region(um))


def main():
    while True:
        print("\n=== WAVELENGTH CONVERTER ===")
        print("1. Convert a wavelength")
        print("2. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            convert()
        elif choice == "2":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
