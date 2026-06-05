
from movie_db import add_rating
from stats import compute_movie_stats, display_movie_stats
from top_movies import top_movies

def main():
    movie_db = {}
    
    print("Movie Rating Analyzer")
    print("=" * 40)
    
    # Input ratings
    while True:
        print("\nEnter movie rating (or type 'done' to finish):")
        title = input("Movie title: ").strip()
        
        if title.lower() == 'done':
            break
        
        if not title:
            print("Movie title cannot be empty. Please try again.")
            continue
        
        try:
            rating = int(input(f"Rating for '{title}' (1-5): "))
            
            # Validate rating range
            if 1 <= rating <= 5:
                add_rating(movie_db, title, rating)
                print(f"✓ Added rating {rating} for '{title}'")
            else:
                print("Error: Rating must be between 1 and 5. Please try again.")
                
        except ValueError:
            print("Error: Please enter a valid integer rating (1-5).")
    
    # Compute and display statistics
    if movie_db:
        print("\n" + "=" * 40)
        print("MOVIE STATISTICS")
        stats = compute_movie_stats(movie_db)
        display_movie_stats(stats)
        
        # Get top n movies
        while True:
            try:
                n = int(input("\nHow many top movies would you like to see? "))
                break
            except ValueError:
                print("Please enter a valid number.")
        
        top_movies_list = top_movies(stats, n)
        
        print("\n" + "=" * 40)
        print(f"TOP {n} MOVIE(S) BY AVERAGE RATING")
        
        if top_movies_list:
            for i, (title, avg_rating, total_ratings) in enumerate(top_movies_list, 1):
                print(f"{i}. {title} - Average: {avg_rating:.2f} (from {total_ratings} rating(s))")
        else:
            print(f"No movies to display. (Requested {n} movies, but none available.)")
            
        if n > len(stats):
            print(f"\nNote: Only {len(stats)} movie(s) available in the database.")
    else:
        print("\nNo ratings were entered. Exiting program.")

if __name__ == "__main__":
    main()