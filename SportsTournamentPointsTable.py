# Sports Tournament Points Table

# Sample list of team points
# (Assume teams are Team A, B, C, D, E in order)
teams = ["Team A", "Team B", "Team C", "Team D", "Team E"]
points = [45, -5, 60, 30, 55]

print("Original Points Table:")
for team, point in zip(teams, points):
    print(f"{team}: {point}")

# 1️⃣ Replace negative points with 0
points = [p if p >= 0 else 0 for p in points]

print("\nPoints After Removing Negative Values:")
for team, point in zip(teams, points):
    print(f"{team}: {point}")

# 2️⃣ Find winner and runner-up
# Combine teams and points for sorting
team_points = list(zip(teams, points))
# Sort by points descending
team_points.sort(key=lambda x: x[1], reverse=True)

winner = team_points[0]
runner_up = team_points[1]

print(f"\nWinner: {winner[0]} with {winner[1]} points")
print(f"Runner-Up: {runner_up[0]} with {runner_up[1]} points")

# 3️⃣ Sort leaderboard (descending order of points)
print("\nLeaderboard (Descending Order):")
for team, point in team_points:
    print(f"{team}: {point}")