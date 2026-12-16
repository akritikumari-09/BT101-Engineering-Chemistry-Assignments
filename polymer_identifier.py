# Assignment 4: Polymer classification and identification

TP = "Thermoplastic"
TS = "Thermosetting"
RUBBER = "Thermosetting elastomer (after vulcanisation)"

# name: (type, monomers, properties, applications, biodegradable)
POLYMERS = {
    "PVC": (TP, "Vinyl chloride", "Rigid, chemical resistant, good insulator",
            "Pipes, cable insulation, flooring", False),
    "PMMA": (TP, "Methyl methacrylate", "Transparent, light, weather resistant",
             "Lenses, aircraft windows, signboards", False),
    "Teflon": (TP, "Tetrafluoroethylene", "Heat and chemical resistant, very low friction",
               "Non-stick coatings, gaskets, bearings", False),
    "Nylon-6": (TP, "Caprolactam", "Strong, tough, abrasion resistant",
                "Tyre cords, ropes, gears", False),
    "Nylon-6,6": (TP, "Hexamethylenediamine + adipic acid",
                  "High strength, high melting point",
                  "Textile fibres, bearings, machine parts", False),
    "Polyester": (TP, "Ethylene glycol + terephthalic acid (PET)",
                  "Strong, crease resistant, low water absorption",
                  "Bottles, fabrics, films", False),
    "Phenol-formaldehyde": (TS, "Phenol + formaldehyde",
                            "Hard, rigid, heat resistant insulator (Bakelite)",
                            "Electrical switches, handles, adhesives", False),
    "Urea-formaldehyde": (TS, "Urea + formaldehyde", "Hard, light coloured, good insulator",
                          "Plywood adhesive, electrical fittings", False),
    "Buna-N": (RUBBER, "1,3-Butadiene + acrylonitrile", "Excellent oil and fuel resistance",
               "Oil seals, fuel hoses, gaskets", False),
    "Buna-S": (RUBBER, "1,3-Butadiene + styrene", "Good abrasion resistance",
               "Tyres, footwear, conveyor belts", False),
    "PLA": (TP, "Lactic acid", "Compostable, stiff, transparent",
            "Packaging, 3D printing, medical sutures", True),
    "PHBV": (TP, "3-Hydroxybutanoic acid + 3-hydroxypentanoic acid",
             "Biodegradable, tough", "Packaging, orthopaedic devices", True),
    "Nylon-2-Nylon-6": (TP, "Glycine + 6-aminohexanoic acid",
                        "Biodegradable polyamide", "Medical and packaging materials", True),
}

# other names the user might type
ALIASES = {
    "ptfe": "Teflon", "bakelite": "Phenol-formaldehyde",
    "phenolformaldehyderesin": "Phenol-formaldehyde",
    "ureaformaldehyderesin": "Urea-formaldehyde",
    "pet": "Polyester", "terylene": "Polyester", "nbr": "Buna-N", "sbr": "Buna-S",
    "polyvinylchloride": "PVC", "polymethylmethacrylate": "PMMA",
}


def normalise(name):
    return name.lower().replace(" ", "").replace("-", "").replace(",", "")


def find_polymer(name):
    key = normalise(name)
    for polymer in POLYMERS:
        if normalise(polymer) == key:
            return polymer
    return ALIASES.get(key)


def show(name):
    kind, monomers, properties, uses, biodegradable = POLYMERS[name]
    print(f"\nPolymer      : {name}")
    print(f"Type         : {kind}")
    print(f"Monomer(s)   : {monomers}")
    print(f"Properties   : {properties}")
    print(f"Applications : {uses}")
    print(f"Biodegradable: {'Yes' if biodegradable else 'No'}")


def list_by_biodegradability():
    for flag, title in ((True, "Biodegradable"), (False, "Non-biodegradable")):
        print(f"\n{title} polymers:")
        for name, data in POLYMERS.items():
            if data[4] == flag:
                print("  -", name)


def main():
    while True:
        print("\n=== POLYMER IDENTIFICATION SYSTEM ===")
        print("1. Identify a polymer")
        print("2. List all polymers")
        print("3. Show biodegradable polymers separately")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            name = find_polymer(input("Enter polymer name: "))
            if name:
                show(name)
            else:
                print("Polymer not found. Use option 2 to see the list.")
        elif choice == "2":
            for name in POLYMERS:
                print("  -", name)
        elif choice == "3":
            list_by_biodegradability()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
