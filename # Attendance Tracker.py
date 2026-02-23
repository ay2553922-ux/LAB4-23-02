# Attendance Tracker

# Sample attendance list (1 = Present, 0 = Absent)
attendance = [1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1]

print("Attendance Record:")
print(attendance)

# 1️⃣ Calculate attendance percentage
total_days = len(attendance)
present_days = attendance.count(1)
percentage = (present_days / total_days) * 100

print("\nAttendance Percentage:", round(percentage, 2), "%")

# 2️⃣ Identify if student is below 75%
if percentage < 75:
    print("Status: Below 75% attendance ⚠️")
else:
    print("Status: Attendance satisfactory ✅")

# 3️⃣ Replace consecutive absences with warning flag
# (If 2 or more consecutive 0s → replace second onward with 'W')

updated_attendance = attendance.copy()

for i in range(1, len(updated_attendance)):
    if updated_attendance[i] == 0 and updated_attendance[i-1] == 0:
        updated_attendance[i] = "W"   # Warning flag

print("\nAttendance After Warning Flags:")
print(updated_attendance)
