countries = "Nigeria,Ghana,Kenya,Egypt,Morocco,South Africa"
date = "26/12/2026"

country_list = countries.split(",")
date_parts = date.split("/")

print(countries)
print(country_list)
print(country_list[0])
print(len(country_list))

print(date)
print(date_parts)
print("Day:", date_parts[0])
print("Month:", date_parts[1])
print("Year:", date_parts[2])

print(" | ".join(country_list))
print("-".join(date_parts))
