def top_movies(movie_stats, n):
    """
    Return top n movies based on average rating.
    
    Parameters:
    movie_stats (list): Sorted list of movie statistics
    n (int): Number of top movies to return
    
    Returns:
    list: Top n movies (or fewer if n exceeds available movies)
    """
    return movie_stats[:n]