countries_str = "Nigeria, Kenya, Ghana, Egypt, South Africa"
date_str = "27/11/2026"

countries_list = countries_str.split(", ")
date_parts = date_str.split("/")

print("African Countries:")
print(countries_list)

print("\nDate Components:")
print("Day:  ", date_parts[0])
print("Month:", date_parts[1])
print("Year: ", date_parts[2])
