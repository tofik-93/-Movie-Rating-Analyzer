def compute_movie_stats(movie_db):
    """
    Process movie database and compute summary statistics.
    
    Parameters:
    movie_db (dict): Dictionary with movie titles and rating lists
    
    Returns:
    list: List of tuples (movie title, average rating, total ratings)
          sorted by average rating in descending order
    """
    stats = []
    
    for title, ratings in movie_db.items():
        average = sum(ratings) / len(ratings)
        total = len(ratings)
        stats.append((title, average, total))
    
    # Sort by average rating in descending order
    stats.sort(key=lambda x: x[1], reverse=True)
    return stats

def display_movie_stats(stats):
    """
    Display movie statistics in a formatted table.
    
    Parameters:
    stats (list): List of movie statistics tuples
    """
    if not stats:
        print("\nNo movies in database yet.")
        return
    
    print("\n" + "=" * 50)
    print(f"{'Movie Title':<30} {'Avg Rating':<12} {'Total Ratings':<10}")
    print("=" * 50)
    
    for title, avg_rating, total_ratings in stats:
        print(f"{title:<30} {avg_rating:<12.2f} {total_ratings:<10}")
    print("=" * 50)