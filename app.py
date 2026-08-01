import os
from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import ast

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

base_dir = os.path.dirname(os.path.abspath(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, 'templates'),
    static_folder=os.path.join(base_dir, 'static')
)

# ==========================
# Load Dataset
# ==========================

def data_path(filename):
    dataset_path = os.path.join(base_dir, 'datasets', filename)
    root_path = os.path.join(base_dir, filename)
    return dataset_path if os.path.exists(dataset_path) else root_path

movies = pd.read_csv(data_path('tmdb_5000_movies.csv'))
credits = pd.read_csv(data_path('tmdb_5000_credits.csv'))

movies = movies.merge(credits, on='title')


# ==========================
# Helper Functions
# ==========================

def convert(text):
    items = []

    try:
        for i in ast.literal_eval(text):
            items.append(i['name'])
    except:
        pass

    return items


def get_director(text):
    directors = []

    try:
        for i in ast.literal_eval(text):
            if i['job'] == 'Director':
                directors.append(i['name'])
    except:
        pass

    return directors


# ==========================
# Feature Engineering
# ==========================

movies = movies[['movie_id',
                 'title',
                 'overview',
                 'genres',
                 'keywords',
                 'cast',
                 'crew',
                 'vote_average',
                 'vote_count']]

movies.dropna(inplace=True)

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
movies['cast'] = movies['cast'].apply(lambda x: convert(x)[:3])
movies['crew'] = movies['crew'].apply(get_director)

movies['overview'] = movies['overview'].apply(lambda x: x.split())

movies['genres'] = movies['genres'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['keywords'] = movies['keywords'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['cast'] = movies['cast'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['crew'] = movies['crew'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['tags'] = (
        movies['overview'] +
        movies['genres'] +
        movies['keywords'] +
        movies['cast'] +
        movies['crew']
)

movies['tags'] = movies['tags'].apply(
    lambda x: " ".join(x)
)

new_df = movies[['movie_id',
                 'title',
                 'tags',
                 'vote_average',
                 'vote_count']]

# ==========================
# TF-IDF Vectorization
# ==========================

tfidf = TfidfVectorizer(stop_words='english')

vectors = tfidf.fit_transform(new_df['tags'])

similarity = cosine_similarity(vectors)

# ==========================
# Weighted Rating Formula
# ==========================

C = new_df['vote_average'].mean()
m = new_df['vote_count'].quantile(0.90)


def weighted_rating(x):
    v = x['vote_count']
    R = x['vote_average']

    return ((v / (v + m)) * R) + ((m / (m + v)) * C)


new_df['score'] = new_df.apply(weighted_rating, axis=1)

# ==========================
# Recommendation Function
# ==========================


def recommend(movie_name):

    movie_name = movie_name.lower()

    matching_movies = new_df[
        new_df['title'].str.lower() == movie_name
    ]

    if matching_movies.empty:
        return []

    movie_index = matching_movies.index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:21]

    recommendations = []

    for i in movie_list:

        idx = i[0]

        recommendations.append({
            'title': new_df.iloc[idx].title,
            'rating': round(
                float(new_df.iloc[idx].vote_average), 1
            ),
            'score': round(
                float(new_df.iloc[idx].score), 2
            )
        })

    recommendations = sorted(
        recommendations,
        key=lambda x: x['score'],
        reverse=True
    )

    return recommendations[:10]


# ==========================
# Routes
# ==========================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/recommend', methods=['POST'])
def get_recommendation():

    movie_name = request.form.get('movie')

    recommendations = recommend(movie_name)

    if len(recommendations) == 0:
        return render_template(
            'index.html',
            error="Movie not found in dataset."
        )

    return render_template(
        'index.html',
        recommendations=recommendations,
        movie_name=movie_name
    )


# ==========================
# Main
# ==========================

if __name__ == '__main__':
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )