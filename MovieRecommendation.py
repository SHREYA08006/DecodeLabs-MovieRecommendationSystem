# import pandas as pd

# # Load dataset
# movies = pd.read_csv("tmdb_5000_movies.csv")

# print("="*50)
# print(" AI MOVIE RECOMMENDATION SYSTEM ")
# print("="*50)

# print("\nDataset Loaded Successfully!")
# print()

# print("Total Movies:", len(movies))
# print()

# print("First 5 Movies:")
# print(movies[['title','vote_average']].head())


import pandas as pd
import ast

# ==========================
# LOAD DATASET
# ==========================

movies = pd.read_csv("tmdb_5000_movies.csv")

# Keep required columns
movies = movies[['title', 'genres', 'vote_average']]

# Remove missing values
movies.dropna(inplace=True)


# ==========================
# EXTRACT GENRES
# ==========================

def extract_genres(text):
    genres = []

    try:
        data = ast.literal_eval(text)

        for item in data:
            genres.append(item['name'].lower())

    except:
        pass

    return genres


movies['genre_list'] = movies['genres'].apply(extract_genres)

# Get all available genres
all_genres = set()

for genre_list in movies['genre_list']:
    for genre in genre_list:
        all_genres.add(genre)

all_genres = sorted(list(all_genres))


# ==========================
# RECOMMENDATION FUNCTION
# ==========================

def recommend(user_input):

    user_genres = user_input.lower().split()

    recommendations = []

    for index, row in movies.iterrows():

        score = 0

        for genre in user_genres:
            if genre in row['genre_list']:
                score += 1

        if score > 0:
            recommendations.append({
                "title": row['title'],
                "rating": row['vote_average'],
                "score": score
            })

    recommendations = sorted(
        recommendations,
        key=lambda x: (x['score'], x['rating']),
        reverse=True
    )

    return recommendations


# ==========================
# MAIN PROGRAM
# ==========================

print("="*60)
print("      AI MOVIE RECOMMENDATION SYSTEM")
print("="*60)

print("\nDataset Loaded Successfully!")

print("\nTotal Movies:", len(movies))

print("\nAvailable Genres:\n")

for genre in all_genres:
    print("-", genre.title())

while True:

    print("\n" + "="*60)

    user_choice = input(
        "\nEnter your favourite genres\n"
        "(Example: action adventure sci-fi)\n\n"
        "Your Choice: "
    )

    results = recommend(user_choice)

    if len(results) == 0:
        print("\nNo matching movies found!")

    else:

        print("\n" + "="*60)
        print("TOP 5 MOVIE RECOMMENDATIONS")
        print("="*60)

        top = results[:5]

        for i, movie in enumerate(top, start=1):

            similarity = int(
                movie['score'] /
                len(user_choice.split()) * 100
            )

            print(f"\n{i}. {movie['title']}")
            print(f"   IMDb Rating : {movie['rating']}")
            print(f"   Match Score : {similarity}%")

    again = input(
        "\nDo you want another recommendation? (y/n): "
    ).lower()

    if again != 'y':
        break

print("\nThank you for using the AI Movie Recommendation System!")
print("Have a great day!")