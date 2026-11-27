raw_name = "   Adeniran Nurudeen  "
raw_email = "   nurudeenamoo13@Gmail.COM   "
raw_phone = "   +1-555-0199   "

clean_name = raw_name.strip().title().replace("  ", " ")
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.strip().replace("-", "")

is_email_valid = "@" in clean_email and "." in clean_email
is_phone_valid = len(clean_phone) >= 10

print("=== Registered Profile ===")
print(f"Name:  {clean_name}")
print(f"Email: {clean_email}")
print(f"Phone: {clean_phone}")
print("--------------------------")
print(f"Is Email Valid? {is_email_valid}")
print(f"Is Phone Valid? {is_phone_valid}")
