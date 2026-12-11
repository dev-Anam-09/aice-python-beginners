records = [
    {"name": "Zainab", "score": 88},
    {"name": "Chinedu", "score": 92},
    {"name": "Amina", "score": 79},
    {"name": "Kwame", "score": 95},
    {"name": "Tunde", "score": 84},
]

total_score = 0
for record in records:
    total_score += record["score"]

average_score = total_score / len(records)

sorted_records = sorted(records, key=lambda person: person["name"])

print("Total Cohort Score:", total_score)
print("Average Cohort Score:", round(average_score, 2))
print("\nStudents Sorted Alphabetically by Name:")
for person in sorted_records:
    print(f"- {person['name']}: {person['score']}")
