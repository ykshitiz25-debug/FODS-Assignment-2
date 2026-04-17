movies = []
for i in range(3):
    movie = {
        "title": input(f"Enter title of movie {i+1}: "),
        "director": input(f"Enter director of movie {i+1}: "),
        "release_year": input(f"Enter release year of movie {i+1}: "),
        "rating": input(f"Enter rating of movie {i+1}: ")
    }
    movies.append(movie)

for m in movies:
    print(f"\nTitle: {m['title']}")
    print(f"Director: {m['director']}")
    print(f"Release Year: {m['release_year']}")
    print(f"Rating: {m['rating']}")