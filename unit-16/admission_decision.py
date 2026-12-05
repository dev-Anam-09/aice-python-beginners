gpa = float(input("Enter your GPA (0.0 - 4.0): "))
age = int(input("Enter your age: "))
has_laptop = input("Do you own a laptop? (yes/no): ").strip().lower() == "yes"

laptop_status = "Yes" if has_laptop else "No"

if gpa >= 3.5 and age >= 16:
    decision = "Admitted with Full Scholarship"
elif gpa >= 2.5 and has_laptop:
    decision = "Admitted to Regular Program"
elif gpa >= 2.5 and not has_laptop:
    decision = "Provisionally Admitted (Laptop Required Before Classes)"
else:
    decision = "Application Declined (Does not meet minimum requirements)"

print("\n--- Application Summary ---")
print(f"Laptop Owned: {laptop_status}")
print(f"Admission Status: {decision}")
