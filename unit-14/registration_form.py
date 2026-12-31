print("=== Registration Form ===")

name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
email = input("Enter your email: ").strip().lower()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))

print("\n--- Registration Successful ---")
print(f"Name: {name}")
print(f"Country: {country}")
print(f"Email: {email}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f}")
