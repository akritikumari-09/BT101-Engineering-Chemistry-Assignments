# BT-101 Engineering Chemistry (Assignments 1-8) Unified Runner
import importlib.util
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSIGNMENTS = [
    ("1", "Water Analysis and Hardness Calculation", "assignment_01_water_hardness/water_hardness.py"),
    ("2", "Boiler Water Treatment and Softening", "assignment_02_water_softening/water_softening.py"),
    ("3", "Lubricants and Their Properties", "assignment_03_lubricant_calculator/lubricant_calculator.py"),
    ("4", "Polymer Classification and Identification", "assignment_04_polymer_identifier/polymer_identifier.py"),
    ("5", "Periodic Properties and Electronic Configuration", "assignment_05_electronic_configuration/electronic_configuration.py"),
    ("6", "Wavelength to Frequency Conversion (IR)", "assignment_06_wavelength_converter/wavelength_converter.py"),
    ("7", "Beer-Lambert Law Calculator (UV)", "assignment_07_beer_lambert/beer_lambert.py"),
    ("8", "IR Functional Group Identification", "assignment_08_ir_identifier/ir_identifier.py"),
]


def run_script(rel_path):
    full_path = os.path.join(BASE_DIR, rel_path)
    spec = importlib.util.spec_from_file_location("assignment_module", full_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if hasattr(mod, "main"):
        mod.main()


def main():
    while True:
        print("\n=======================================================")
        print("   BT-101 ENGINEERING CHEMISTRY - ASSIGNMENTS (1-8)")
        print("   Faculty: Dr. Swati Dubey | Deadline: 17 Dec 2026")
        print("=======================================================")
        for num, title, _ in ASSIGNMENTS:
            print(f"{num}. {title}")
        print("9. Exit")
        choice = input("Select an assignment (1-9): ").strip()
        if choice == "9":
            print("Exiting BT-101 Suite.")
            break
        matched = next((item for item in ASSIGNMENTS if item[0] == choice), None)
        if matched:
            run_script(matched[2])
        else:
            print("Invalid choice. Please enter 1 to 9.")


if __name__ == "__main__":
    main()
