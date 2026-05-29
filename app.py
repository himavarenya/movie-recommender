import streamlit as st
import pickle

from src.infer import MovieRecommender
from src.tmdb_api import fetch_movie_details


st.set_page_config(
    page_title="Netflix AI Recommender",
    page_icon="🎬",
    layout="wide"
)


@st.cache_resource
def load_model():
    return MovieRecommender()


@st.cache_data
def load_movies():

    with open(
        "models/movies.pkl",
        "rb"
    ) as f:

        return pickle.load(f)


recommender = load_model()

movies_df = load_movies()

st.title("🎬 Netflix-Style AI Movie Recommender")

st.markdown(
    """
Find movies similar to your favorites using
Sentence Transformers + FAISS.
"""
)

movie_names = sorted(
    movies_df["title"].tolist()
)

selected_movie = st.selectbox(
    "🔍 Search Movie",
    movie_names,
    index=None,
    placeholder="Start typing..."
)

top_k = st.slider(
    "Number of Recommendations",
    5,
    20,
    10
)

if st.button("Recommend"):

    if selected_movie is None:

        st.warning(
            "Select a movie first."
        )

    else:

        recommendations = recommender.recommend(
            selected_movie,
            top_k
        )

        st.markdown(
            f"# 🍿 Because you watched **{selected_movie}**"
        )

        for start in range(
            0,
            len(recommendations),
            5
        ):

            cols = st.columns(5)

            batch = recommendations[
                start:start + 5
            ]

            for col, (
                movie,
                similarity
            ) in zip(
                cols,
                batch
            ):

                details = fetch_movie_details(
                    movie
                )

                with col:

                    if details["poster"]:

                        st.image(
                            details["poster"],
                            use_container_width=True
                        )

                    st.markdown(
                        f"### {movie}"
                    )

                    st.caption(
                        f"📅 {details['year']}"
                    )

                    st.caption(
                        f"⭐ Similarity: {similarity}%"
                    )

                    st.caption(
                        f"🎭 TMDB Rating: {details['rating']}"
                    )

                    overview = details[
                        "overview"
                    ]

                    if len(overview) > 120:

                        overview = (
                            overview[:120]
                            + "..."
                        )

                    st.write(
                        overview
                    )