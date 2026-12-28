"""IF-THEN production rules for diagnosing common car faults."""

print("===== CAR FAULT DIAGNOSIS EXPERT SYSTEM =====")

battery = input("Is the battery working properly? (yes/no): ").strip().lower()
fuel = input("Is fuel available? (yes/no): ").strip().lower()
engine = input("Is the engine overheating? (yes/no): ").strip().lower()
sound = input("Is there an unusual noise? (yes/no): ").strip().lower()
start = input("Is the car starting? (yes/no): ").strip().lower()

print("\n===== DIAGNOSIS RESULT =====")

if battery == "no":
    print("Problem: Battery is weak or dead.")
    print("Solution: Charge or replace the battery.")
elif fuel == "no":
    print("Problem: Fuel is empty.")
    print("Solution: Refill the fuel tank.")
elif engine == "yes":
    print("Problem: Engine overheating.")
    print("Solution: Check coolant and radiator.")
elif sound == "yes":
    print("Problem: Unusual engine noise.")
    print("Solution: Check engine components.")
elif start == "no":
    print("Problem: Starter motor problem.")
    print("Solution: Check the starter motor.")
else:
    print("No major car fault detected.")

print("\nDiagnosis Completed.")
