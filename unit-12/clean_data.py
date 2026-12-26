name = "  bATHOLOMEW oKORO  "
city = "  aWKA nIGERIA  "

clean_name = name.strip().title()
clean_city = city.strip().title()

print(name)
print(clean_name)
print(city)
print(clean_city)

print(clean_city.replace("Nigeria", "Africa"))
print(clean_name.replace("Okoro", "Batho"))
