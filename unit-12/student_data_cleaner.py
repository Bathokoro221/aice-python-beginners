name = "  bATHOLOMEW oKORO  "
email = "  Batholomew.Okoro@EXAMPLE.COM  "
phone = "  0803-123-4567  "
city = "  aWKA, nIGERIA  "

clean_name = name.strip().title()
clean_email = email.strip().lower()
clean_phone = phone.strip().replace("-", "")
clean_city = city.strip().title()

print("Messy name:", name)
print("Clean name:", clean_name)
print("Messy email:", email)
print("Clean email:", clean_email)
print("Messy phone:", phone)
print("Clean phone:", clean_phone)
print("Clean city:", clean_city)

print("Email has @:", "@" in clean_email)
print("Email has .com:", ".com" in clean_email)
print("Phone length:", len(clean_phone))
print("Name length:", len(clean_name))
