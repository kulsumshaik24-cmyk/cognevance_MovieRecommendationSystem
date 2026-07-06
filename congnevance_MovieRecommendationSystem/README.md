Markdown

\# Movie Recommendation System 🎬



An interactive, responsive full-stack AI/ML filtering dashboard that parses historical dataset matrices to surface personalized movie recommendations based on user genre parameters and star ratings.



\##  Repository Directory Architecture

```text

cognevance\_MovieRecommendationSystem/

│

├── Backend/

│   ├── app.py               # Main Flask Server \& Pandas Core Data Pipeline

│

├── data/

│   ├── movies.csv           # Movies Dataset (ID, Title, Genres)

│   └── ratings.csv          # Ratings Dataset (User ID, Movie ID, Rating)

│

├── frontend/

│   ├── static/

│   │   └── style.css        # Dashboard Visual Aesthetics

│   └── templates/

│       └── index.html       # Dynamic Jinja2 Web Presentation Layout

│

├── outputs/

│   ├── popular\_movies.png   # Analytical Bar Graph Output

│   └── genre\_distribution.png # Dataset Genre Trend Plot

│

├── requirements.txt         # Project Dependency Stack Mapping

└── README.md                # System Documentation Manual

