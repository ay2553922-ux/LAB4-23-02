# Salary Processing System

# Sample list of employee salaries
salaries = [25000, 52000, 48000, 75000, 30000, 90000, 15000, 60000]

print("Original Salaries:")
print(salaries)

# Define minimum wage
minimum_wage = 20000

# 1️⃣ Remove salaries below minimum wage
valid_salaries = [s for s in salaries if s >= minimum_wage]

print("\nAfter Removing Salaries Below Minimum Wage:")
print(valid_salaries)

# 2️⃣ Add 5% bonus to employees with salary > 50,000
bonus_salaries = []
for s in valid_salaries:
    if s > 50000:
        s += s * 0.05
    bonus_salaries.append(s)

print("\nAfter Adding 5% Bonus (>50,000):")
print(bonus_salaries)

# 3️⃣ Sort salaries in descending order
bonus_salaries.sort(reverse=True)

print("\nSalaries in Descending Order:")
print(bonus_salaries)

# 4️⃣ Display top 3 highest salaries
top_3 = bonus_salaries[:3]

print("\nTop 3 Highest Salaries:")
print(top_3)