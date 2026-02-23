# Student Marks Analyzer

# Sample list of student marks
marks = [95, 102, 67, -5, 88, 76, 100, 54, 120, 89, 73]

print("Original Marks:")
print(marks)

# 1️⃣ Remove invalid marks (less than 0 or greater than 100)
valid_marks = [m for m in marks if 0 <= m <= 100]

print("\nValid Marks:")
print(valid_marks)

if len(valid_marks) == 0:
    print("\nNo valid marks to analyze.")
else:
    # 2️⃣ Calculate average
    average = sum(valid_marks) / len(valid_marks)
    print("\nAverage Marks:", round(average, 2))

    # 3️⃣ Find topper(s)
    highest = max(valid_marks)
    toppers = [m for m in valid_marks if m == highest]
    print("Topper Marks:", toppers)

    # 4️⃣ Display grade based on average
    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    print("Grade Based on Average:", grade)