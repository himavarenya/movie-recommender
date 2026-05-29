import requests
import streamlit as st

API_KEY = st.secrets["TMDB_API_KEY"]


def fetch_movie_details(movie_name):

    try:

        url = (
            "https://api.themoviedb.org/3/search/movie"
            f"?api_key={API_KEY}"
            f"&query={movie_name}"
        )

        response = requests.get(
            url,
            timeout=10
        )

        data = response.json()

        if len(data["results"]) == 0:
            return None

        movie = data["results"][0]

        poster_path = movie.get(
            "poster_path"
        )

        poster_url = None

        if poster_path:

            poster_url = (
                "https://image.tmdb.org/t/p/w500"
                + poster_path
            )

        return {
            "poster": poster_url,
            "overview": movie.get(
                "overview",
                "No overview available."
            ),
            "year": (
                movie.get(
                    "release_date",
                    ""
                )[:4]
                if movie.get("release_date")
                else "N/A"
            ),
            "rating": movie.get(
                "vote_average",
                "N/A"
            )
        }

    except Exception:

        return {
            "poster": None,
            "overview": "No overview available.",
            "year": "N/A",
            "rating": "N/A"
        }