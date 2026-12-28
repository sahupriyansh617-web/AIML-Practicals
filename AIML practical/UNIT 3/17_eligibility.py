"""Illustrative classroom rules only. Actual legal requirements vary."""
age = int(input("Enter age in years: "))
if age < 0:
    raise ValueError("Age cannot be negative")
registered = input("Registered voter? (yes/no): ").strip().lower() == "yes"
licensed = input("Valid car licence? (yes/no): ").strip().lower() == "yes"
print("Eligible under sample rules")
print("Voting:", age >= 18 and registered)
print("Driving a car:", age >= 18 and licensed)
print("Adult employment:", age >= 18)
