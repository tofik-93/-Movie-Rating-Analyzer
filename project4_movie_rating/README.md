# Movie Rating Analyzer

## Description
Manages and analyzes movie ratings from multiple users. Stores data in a dictionary with movie titles as keys and rating lists as values.

## Modules
- `main.py`: Entry point and user interface
- `movie_db.py`: Contains `add_rating()` function
- `stats.py`: Contains `compute_movie_stats()` function
- `top_movies.py`: Contains `top_movies()` function

## Functions
- `add_rating(movie_db, title, rating)`: Adds rating to database
- `compute_movie_stats(movie_db)`: Calculates averages and sorts
- `top_movies(movie_stats, n)`: Returns top n movies

## Usage
```bash
python main.py
