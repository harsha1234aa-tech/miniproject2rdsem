import json
import os
FILE_NAME = "movies.json"
def load_movies():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)
def view_movies():
    movies = load_movies()
    if not movies:
        print("No movies found in your watchlist!")
        return
    print("\n----- YOUR MOVIE WATCHLIST -----")
    for index, movie in enumerate(movies, start=1):
        print(f"\nMovie {index}")
        print("Title:", movie["title"])
        print("Genre:", movie["genre"])
        print("Year:", movie["year"])
        print("Watched:", "Yes" if movie["watched"] else "No")
def search_movie(title):
    movies = load_movies()
    found = False
    for movie in movies:
        if title.lower() in movie["title"].lower():
            print("\nMovie Found!")
            print("Title:", movie["title"])
            print("Genre:", movie["genre"])
            print("Year:", movie["year"])
            print("Watched:", "Yes" if movie["watched"] else "No")
            found = True
    if not found:
        print("Movie not found in your watchlist!")
if __name__ == "__main__":
    print("\n1. View All Movies")
    print("2. Search Movie")
    choice = input("Enter your choice: ")
    if choice == "1":
        view_movies()
    elif choice == "2":
        title = input("Enter movie title to search: ")
        search_movie(title)
    else:
        print("Invalid choice!")
