base_score = 10
multiplier = 2
bonus = 5

result_without_parentheses = base_score + multiplier * bonus  

result_with_parentheses = (base_score + multiplier) * bonus  

print("--- Precedence & Parentheses ---")
print(f"Without Parentheses (10 + 2 * 5): {result_without_parentheses}")
print(f"With Parentheses    ((10 + 2) * 5): {result_with_parentheses}")
print()

# Part 2: Score Tracker using Augmented Assignment Operators (+=, -=, *=)
player_score = 0
print("--- Game Score Tracker ---")
print(f"Initial Score: {player_score}")

# 1. Earn points for completing a quest (+=)
player_score += 150
print(f"After completing quest (+150):    {player_score}")

# 2. Apply a power-up multiplier (*=)
player_score *= 2
print(f"After double-points power-up (*2): {player_score}")

# 3. Take damage penalty (-=)
player_score -= 45
print(f"After taking damage (-45):         {player_score}")
