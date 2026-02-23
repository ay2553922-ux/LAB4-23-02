# Online Exam Result Processor

# Sample list of student scores
scores = [25, 32, 45, 67, 30, 90, 34, 50, 28, 76]

print("Original Scores:")
print(scores)

# 1️⃣ Remove lowest 2 scores
sorted_scores = sorted(scores)
updated_scores = sorted_scores[2:]   # Remove first 2 lowest

print("\nAfter Removing Lowest 2 Scores:")
print(updated_scores)

# 2️⃣ Add grace marks of 5 to students scoring between 30–35
for i in range(len(updated_scores)):
    if 30 <= updated_scores[i] <= 35:
        updated_scores[i] += 5

print("\nAfter Adding Grace Marks (30–35):")
print(updated_scores)

# 3️⃣ Count number of students passed (≥ 40)
passed_students = len([s for s in updated_scores if s >= 40])

print("\nNumber of Students Passed:", passed_students)