import os
import pandas as pd
import matplotlib.pyplot as plt

# Define folder directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, '..', 'outputs')

# Ensure the output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

try:
    movies_df = pd.read_csv(os.path.join(DATA_DIR, 'movies.csv'))
    ratings_df = pd.read_csv(os.path.join(DATA_DIR, 'ratings.csv'))
    
    # 1. CHART 1: Top 10 Most Popular Movies (By Rating Count)
    plt.figure(figsize=(10, 5))
    top_movies = ratings_df['movieId'].value_counts().head(10).reset_index()
    top_movies.columns = ['movieId', 'count']
    top_movies = pd.merge(top_movies, movies_df, on='movieId')
    
    plt.barh(top_movies['title'], top_movies['count'], color='#6c5ce7')
    plt.gca().invert_yaxis()  # Put the top movie at the top
    plt.title('Top 10 Most Popular Movies (Highest Rating Counts)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of User Ratings')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'popular_movies.png'), dpi=300)
    plt.close()
    print("✅ Chart 1 saved: outputs/popular_movies.png")

    # 2. CHART 2: Genre Distribution Analysis
    plt.figure(figsize=(10, 5))
    # Split the genre column strings separated by "|" and count them
    all_genres = movies_df['genres'].str.split('|').explode()
    genre_counts = all_genres.value_counts().head(10)
    
    genre_counts.plot(kind='bar', color='#1f4068')
    plt.title('Distribution of Top 10 Movie Genres in Dataset', fontsize=14, fontweight='bold')
    plt.ylabel('Movie Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'genre_distribution.png'), dpi=300)
    plt.close()
    print("✅ Chart 2 saved: outputs/genre_distribution.png")
    
    print("\n🎉 Task 6 Visualizations generated successfully inside your 'outputs/' folder!")

except Exception as e:
    print(f"❌ Error compiling statistics: {e}")