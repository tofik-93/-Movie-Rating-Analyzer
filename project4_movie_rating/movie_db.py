def add_rating(movie_db, title, rating):
    """
    Add a rating for a given movie title.
    
    Parameters:
    movie_db (dict): Dictionary with movie titles as keys and rating lists as values
    title (str): Movie title
    rating (int): Rating value (1-5)
    
    Returns:
    dict: Updated movie database
    """
    if title in movie_db:
        movie_db[title].append(rating)
    else:
        movie_db[title] = [rating]
    return movie_db