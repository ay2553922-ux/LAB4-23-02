# Temperature Monitoring System

# Sample list of daily temperatures for a month
temperatures = [32, 35, 41, 38, 45, 47, 29, 33, 42, 39, 36, 48, 31, 30, 44, 46, 37, 40, 34, 43, 41, 32, 35, 39, 28, 50, 33, 37, 42, 36]

print("Daily Temperatures:")
print(temperatures)

# 1️⃣ Find hottest and coldest day
hottest = max(temperatures)
coldest = min(temperatures)

print("\nHottest Temperature:", hottest, "°C")
print("Coldest Temperature:", coldest, "°C")

# 2️⃣ Replace temperatures above 45°C with “Heat Alert”
processed_temps = ["Heat Alert" if t > 45 else t for t in temperatures]

print("\nTemperatures After Heat Alerts:")
print(processed_temps)

# 3️⃣ Count number of extreme days (> 40°C)
extreme_days = len([t for t in temperatures if t > 40])

print("\nNumber of Extreme Days (>40°C):", extreme_days)