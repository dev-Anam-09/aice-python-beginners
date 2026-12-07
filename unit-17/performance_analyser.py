# List of six student scores
scores = [95, 82, 67, 45, 78, 59]

# Initialize accumulators and counters
total_score = 0
passed_count = 0
failed_count = 0

print("Student Grades:")

for score in scores:
    total_score += score

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

       if score >= 60:
        passed_count += 1
    else:
        failed_count += 1

    print(f"Score: {score} -> Grade: {grade}")

average_score = total_score / len(scores)

print("\n--- Performance Summary ---")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")
print(f"Average Score: {average_score:.2f}")
