# Movie Rating System

# Sample list of ratings (1–5, may include invalid ratings)
ratings = [5, 3, 6, 4, 2, 0, 5, 1, 5, 4, 3, 7]

print("Original Ratings:")
print(ratings)

# 1️⃣ Remove invalid ratings (only keep 1–5)
valid_ratings = [r for r in ratings if 1 <= r <= 5]
print("\nValid Ratings:")
print(valid_ratings)

# 2️⃣ Find average rating
if valid_ratings:
    average_rating = sum(valid_ratings) / len(valid_ratings)
    print("Average Rating:", round(average_rating, 2))
else:
    print("No valid ratings to calculate average.")

# 3️⃣ Count how many 5-star ratings
five_star_count = valid_ratings.count(5)
print("Number of 5-Star Ratings:", five_star_count)

# 4️⃣ Sort ratings in ascending order
valid_ratings.sort()
print("Ratings Sorted in Ascending Order:")
print(valid_ratings)