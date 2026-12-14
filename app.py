import streamlit as st
import joblib
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

movies = joblib.load("models/movie_list.pkl")
similarity = joblib.load("models/similarity.pkl")


# Fetch movie poster
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    try:
        response = requests.get(url, params={"api_key": API_KEY}, timeout=10)
        response.raise_for_status()

        poster_path = response.json().get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

    except requests.RequestException:
        return None

    return None


def recommend(movie):
    index = movies[movies["title"] == movie].index[0]

    distances = sorted(enumerate(similarity[index]), key=lambda x: x[1], reverse=True)

    names = []
    posters = []

    for i, _ in distances[1:6]:
        movie_id = movies.iloc[i]["id"]

        names.append(movies.iloc[i]["title"])
        posters.append(fetch_poster(movie_id))

    return names, posters


# Streamlit UI
st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox("Select a movie", movies["title"].values)

if st.button("Recommend"):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.write(name)
            if poster:
                st.image(poster)
