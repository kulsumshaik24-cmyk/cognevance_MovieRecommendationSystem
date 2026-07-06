import os
import pandas as pd
from flask import Flask, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, '..', 'frontend', 'templates')
STATIC_PATH = os.path.join(BASE_DIR, '..', 'frontend', 'static')

app = Flask(
    __name__, 
    template_folder=TEMPLATE_PATH, 
    static_folder=STATIC_PATH
)

DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
MOVIES_PATH = os.path.join(DATA_DIR, 'movies.csv')
RATINGS_PATH = os.path.join(DATA_DIR, 'ratings.csv')

movie_stats = None

try:
    movies_df = pd.read_csv(MOVIES_PATH)
    ratings_df = pd.read_csv(RATINGS_PATH)
    
    movies_df.dropna(inplace=True)
    ratings_df.dropna(inplace=True)
    movies_df.drop_duplicates(subset=['movieId'], inplace=True)
    
    # Calculate both Average Rating AND total Number of Ratings (Popularity)
    stats_df = ratings_df.groupby('movieId').agg(
        avg_rating=('rating', 'mean'),
        rating_count=('rating', 'count')
    ).reset_index()
    
    stats_df['avg_rating'] = stats_df['avg_rating'].round(1)
    
    # Merge metrics into main dataframe
    movie_stats = pd.merge(movies_df, stats_df, on='movieId', how='left')
    movie_stats['avg_rating'] = movie_stats['avg_rating'].fillna(0.0)
    movie_stats['rating_count'] = movie_stats['rating_count'].fillna(0)
    
    print("✅ Recommender Engine Preloaded!")
except FileNotFoundError:
    print("⚠️ Dataset files not found.")


def get_movie_recommendations(search_query, selected_genre, min_rating):
    if movie_stats is None:
        return []
        
    filtered_df = movie_stats.copy()

    # 1. Step 1: Filter down rows based on Genre and Rating boundaries
    if selected_genre and selected_genre != "All":
        filtered_df = filtered_df[filtered_df['genres'].str.contains(selected_genre, case=False, na=False)]

    if min_rating:
        filtered_df = filtered_df[filtered_df['avg_rating'] >= float(min_rating)]

    # 2. Step 2: If a user typed a specific movie, prioritize finding recommendations related to it
    if search_query:
        # Check if the searched movie exists in our filtered list
        match_check = filtered_df[filtered_df['title'].str.contains(search_query, case=False, na=False)]
        if not match_check.empty:
            # Sort remaining movies by rating_count to surface the most POPULAR items first!
            filtered_df = filtered_df.sort_values(by='rating_count', ascending=False)
        else:
            return []

    else:
        # If no text search query, just show the top trending movies for that genre selection
        filtered_df = filtered_df.sort_values(by=['rating_count', 'avg_rating'], ascending=False)

    if filtered_df.empty:
        return []

    # Pull out the top 6 trending recommendation items
    top_matches = filtered_df.head(6)
    
    results = []
    for _, row in top_matches.iterrows():
        clean_title = row['title']
        
        # Pick background placeholder covers based on genre classes
        poster_url = "https://images.unsplash.com/photo-1536440136628-849c177e76a1?q=80&w=300&auto=format&fit=crop"
        if "horror" in row['genres'].lower():
            poster_url = "https://images.unsplash.com/photo-1505635552518-3448ff116af3?q=80&w=300&auto=format&fit=crop"
        elif "comedy" in row['genres'].lower():
            poster_url = "https://images.unsplash.com/photo-1517604931442-7e0c8ed2963c?q=80&w=300&auto=format&fit=crop"
        elif "sci-fi" in row['genres'].lower() or "action" in row['genres'].lower():
            poster_url = "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?q=80&w=300&auto=format&fit=crop"

        results.append({
            'title': clean_title,
            'genres': row['genres'].replace('|', ', '),
            'avg_rating': row['avg_rating'] if row['avg_rating'] > 0 else "N/A",
            'poster_url': poster_url
        })
        
    return results


@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []
    searched_movie = ""
    selected_genre = "All"
    selected_rating = "1"
    has_searched = False

    if request.method == "POST":
        has_searched = True
        searched_movie = request.form.get("movie", "")
        selected_genre = request.form.get("genre", "All")
        selected_rating = request.form.get("min_rating", "1")
        
        recommendations = get_movie_recommendations(searched_movie, selected_genre, selected_rating)

    return render_template(
        "index.html", 
        recommendations=recommendations, 
        searched_movie=searched_movie,
        selected_genre=selected_genre,
        selected_rating=selected_rating,
        has_searched=has_searched
    )


if __name__ == "__main__":
    app.run(debug=True)