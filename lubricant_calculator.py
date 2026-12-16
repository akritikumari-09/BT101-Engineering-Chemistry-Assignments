# Assignment 3: Lubricant properties and Viscosity Index (ASTM D2270)
from math import log10

# ASTM D2270 coefficients: (upper limit of KV100, a, b, c, d, e, f)
# L = a*Y^2 + b*Y + c   and   H = d*Y^2 + e*Y + f,  where Y = KV at 100 deg C
TABLE = [
    (3.8, 1.14673, 1.7576, -0.109, 0.84155, 1.5521, -0.077),
    (4.4, 3.38095, -15.4952, 33.196, 0.78571, 1.7929, -0.183),
    (5.0, 2.5000, -7.2143, 13.812, 0.82143, 1.5679, 0.119),
    (6.4, 0.10100, 16.635, -45.469, 0.04985, 9.1613, -18.557),
    (7.0, 3.35714, -23.5643, 78.466, 0.22619, 7.7369, -16.656),
    (7.7, 0.01191, 21.475, -72.870, 0.79762, -0.7321, 14.610),
    (9.0, 0.41858, 16.1558, -56.040, 0.05794, 10.5156, -28.240),
    (12.0, 0.88779, 7.5527, -16.600, 0.26665, 6.7015, -10.810),
    (15.0, 0.76720, 10.7972, -38.180, 0.20073, 8.4658, -22.490),
    (18.0, 0.97305, 5.3135, -2.200, 0.28889, 5.9741, -4.930),
    (22.0, 0.97256, 5.2500, -0.980, 0.24504, 7.4160, -16.730),
    (28.0, 0.91413, 7.4759, -21.820, 0.20323, 9.1267, -34.230),
    (40.0, 0.87031, 9.7157, -50.770, 0.18411, 10.1015, -46.750),
    (55.0, 0.84703, 12.6752, -133.310, 0.17029, 11.4866, -80.620),
    (70.0, 0.85921, 11.1009, -83.190, 0.17130, 11.3680, -76.940),
    (float("inf"), 0.83531, 14.6731, -216.246, 0.16841, 11.8493, -96.947),
]


def viscosity_index(v40, v100):
    for upper, a, b, c, d, e, f in TABLE:
        if v100 < upper:
            break
    low = a * v100 ** 2 + b * v100 + c     # L: oil of VI = 0
    high = d * v100 ** 2 + e * v100 + f    # H: oil of VI = 100
    if v40 >= high:                        # VI of 100 or less
        return (low - v40) / (low - high) * 100
    n = (log10(high) - log10(v40)) / log10(v100)
    return (10 ** n - 1) / 0.00715 + 100   # VI above 100


def vi_class(vi):
    if vi < 35:
        return "Low VI"
    elif vi < 80:
        return "Medium VI"
    elif vi <= 110:
        return "High VI"
    return "Very high VI"


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def read_oil(label):
    print(f"\n--- {label} ---")
    while True:
        v40 = get_number("Kinematic viscosity at 40 deg C (cSt): ")
        v100 = get_number("Kinematic viscosity at 100 deg C (cSt): ")
        if v100 >= 2 and v40 > v100:
            break
        print("Need KV100 >= 2 cSt and KV40 > KV100. Try again.")
    flash = get_number("Flash point (deg C): ")
    fire = get_number("Fire point (deg C): ")
    cloud = get_number("Cloud point (deg C): ")
    pour = get_number("Pour point (deg C): ")

    vi = round(viscosity_index(v40, v100))
    print(f"\nResults for {label}")
    print(f"Viscosity ratio (KV40/KV100) = {v40 / v100:.2f}")
    print(f"Viscosity Index = {vi} ({vi_class(vi)})")
    print(f"Flash point = {flash} deg C, Fire point = {fire} deg C")
    if fire > flash:
        print("Check passed: fire point is higher than flash point.")
    else:
        print("Warning: fire point should be higher than flash point. Check readings.")
    print(f"Cloud point = {cloud} deg C, Pour point = {pour} deg C")
    return vi


def main():
    while True:
        print("\n=== LUBRICANT PROPERTY CALCULATOR ===")
        print("1. Analyse one oil")
        print("2. Compare two oils")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            read_oil("Oil")
        elif choice == "2":
            vi_a = read_oil("Oil A")
            vi_b = read_oil("Oil B")
            if vi_a > vi_b:
                print(f"\nOil A has the higher VI ({vi_a} > {vi_b}).")
            elif vi_b > vi_a:
                print(f"\nOil B has the higher VI ({vi_b} > {vi_a}).")
            else:
                print(f"\nBoth oils have the same VI ({vi_a}).")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
