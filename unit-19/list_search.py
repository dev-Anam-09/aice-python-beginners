countries = ["Ghana", "Nigeria", "Kenya", "Egypt", "Rwanda", "Senegal", "Morocco"]

is_kenya_present = "Kenya" in countries
print("Is 'Kenya' in the list?", is_kenya_present)

is_brazil_present = "Brazil" in countries
print("Is 'Brazil' in the list?", is_brazil_present)

rwanda_index = countries.index("Rwanda")
print("Index position of 'Rwanda':", rwanda_index)
