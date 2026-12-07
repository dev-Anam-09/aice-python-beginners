
score = int(input("Enter a score (0-100): "))

while score < 0 or score > 100:
    print("Invalid score. Please enter a value between 0 and 100.")
    score = int(input("Enter a score (0-100): "))

print(f"Valid score received: {score}")
