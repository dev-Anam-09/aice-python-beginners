
# Define two messy strings with extra whitespace and inconsistent capitalization
raw_string1 = "   hElLo, I aM aN aI ASSISTANT!   "
raw_string2 = "  python_is_a_Great_LANGUAGE  "

# Clean String 1: Remove outer whitespace, convert to title case, and replace exclamation with period
clean_string1 = raw_string1.strip().title().replace("!", ".")

# Clean String 2: Remove outer whitespace, convert to lower case, and replace underscores with spaces
clean_string2 = raw_string2.strip().lower().replace("_", " ")

# Print results
print("--- String 1 ---")
print("Original:", repr(raw_string1))
print("Cleaned: ", repr(clean_string1))

print("\n--- String 2 ---")
print("Original:", repr(raw_string2))
print("Cleaned: ", repr(clean_string2))
