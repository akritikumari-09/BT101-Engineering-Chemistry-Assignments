# Assignment 5: Electronic configuration and periodic properties

SYMBOLS = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co "
           "Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb "
           "Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re "
           "Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es "
           "Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()

ORDER = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d",
         "5p", "6s", "4f", "5d", "6p", "7s", "5f", "6d", "7p"]
CAPACITY = {"s": 2, "p": 6, "d": 10, "f": 14}
NOBLE = [2, 10, 18, 36, 54, 86, 118]

# elements whose real configuration differs from the simple Aufbau rule
EXCEPTIONS = {
    24: {"3d": 5, "4s": 1}, 29: {"3d": 10, "4s": 1}, 41: {"4d": 4, "5s": 1},
    42: {"4d": 5, "5s": 1}, 44: {"4d": 7, "5s": 1}, 45: {"4d": 8, "5s": 1},
    46: {"4d": 10, "5s": 0}, 47: {"4d": 10, "5s": 1}, 57: {"4f": 0, "5d": 1},
    58: {"4f": 1, "5d": 1}, 64: {"4f": 7, "5d": 1}, 78: {"5d": 9, "6s": 1},
    79: {"5d": 10, "6s": 1}, 89: {"5f": 0, "6d": 1}, 90: {"5f": 0, "6d": 2},
    91: {"5f": 2, "6d": 1}, 92: {"5f": 3, "6d": 1}, 93: {"5f": 4, "6d": 1},
    96: {"5f": 7, "6d": 1}, 103: {"6d": 0, "7p": 1},
}


def aufbau(z):
    config, left = {}, z
    for sub in ORDER:
        if left == 0:
            break
        config[sub] = min(left, CAPACITY[sub[1]])
        left -= config[sub]
    return config


def actual_config(z):
    config = aufbau(z)
    config.update(EXCEPTIONS.get(z, {}))
    return config


def text(config):
    return " ".join(f"{sub}{n}" for sub, n in config.items() if n > 0)


def period(z):
    for number, last in enumerate(NOBLE, start=1):
        if z <= last:
            return number


def block(z):
    if z <= 2:
        return "s"
    if 58 <= z <= 71 or 90 <= z <= 103:
        return "f"
    p = period(z)
    if z - NOBLE[p - 2] <= 2:
        return "s"
    if z > NOBLE[p - 1] - 6:
        return "p"
    return "d"


def valence_electrons(z):
    config, n, b = actual_config(z), period(z), block(z)
    if b in ("s", "p"):
        return sum(e for sub, e in config.items() if int(sub[0]) == n)
    if b == "d":
        outer = config.get(f"{n}s", 0)
        if z in (30, 48, 80, 112):        # d-subshell completely filled
            return outer
        return outer + config.get(f"{n - 1}d", 0)
    return config.get(f"{n}s", 0)         # f-block: outermost shell


def classify(z):
    b = block(z)
    if b == "f":
        return "Inner-transition element"
    if b == "d":
        if z in (30, 48, 80, 112):
            return "d-block element (not a true transition element)"
        return "Transition element"
    if z in NOBLE:
        return "Representative element (noble gas)"
    return "Representative element"


def analyse():
    try:
        z = int(input("Enter atomic number (1-118): "))
    except ValueError:
        print("Please enter a whole number.")
        return
    if not 1 <= z <= 118:
        print("Atomic number must be between 1 and 118.")
        return
    print(f"Element: {SYMBOLS[z - 1]} (Z = {z})")
    print("Configuration (Aufbau):", text(aufbau(z)))
    if z in EXCEPTIONS:
        print("Observed configuration :", text(actual_config(z)), "(exception)")
    print(f"Period: {period(z)}   Block: {block(z)}")
    print("Valence electrons:", valence_electrons(z))
    print("Classification:", classify(z))


def first_twenty():
    print(f"\n{'Z':<4}{'Symbol':<8}{'Configuration':<32}Valence e-")
    for z in range(1, 21):
        print(f"{z:<4}{SYMBOLS[z - 1]:<8}{text(actual_config(z)):<32}{valence_electrons(z)}")


def main():
    while True:
        print("\n=== ELECTRONIC CONFIGURATION CALCULATOR ===")
        print("1. Analyse an element")
        print("2. Show database of first 20 elements")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            analyse()
        elif choice == "2":
            first_twenty()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
