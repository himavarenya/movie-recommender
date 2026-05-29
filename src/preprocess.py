import pandas as pd
import ast


def convert(text):
    L = []

    for i in ast.literal_eval(text):
        L.append(i["name"])

    return L


def fetch_director(text):
    L = []

    for i in ast.literal_eval(text):

        if i["job"] == "Director":
            L.append(i["name"])

    return L


def preprocess():

    movies = pd.read_csv(
        "data/tmdb_5000_movies.csv"
    )

    credits = pd.read_csv(
        "data/tmdb_5000_credits.csv"
    )

    movies = movies.merge(
        credits,
        left_on="id",
        right_on="movie_id"
    )

    movies = movies[
        [
            "title_x",
            "overview",
            "genres",
            "keywords",
            "cast",
            "crew"
        ]
    ]

    movies.dropna(inplace=True)

    movies["genres"] = movies["genres"].apply(convert)

    movies["keywords"] = movies["keywords"].apply(convert)

    movies["cast"] = movies["cast"].apply(
        lambda x: convert(x)[:3]
    )

    movies["crew"] = movies["crew"].apply(
        fetch_director
    )

    movies["overview"] = movies["overview"].apply(
        lambda x: x.split()
    )

    # Remove spaces

    movies["genres"] = movies["genres"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["keywords"] = movies["keywords"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["cast"] = movies["cast"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    movies["crew"] = movies["crew"].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

    # Weighted tags

    movies["tags"] = (
        movies["genres"] * 3
        + movies["keywords"] * 3
        + movies["cast"] * 2
        + movies["crew"] * 2
        + movies["overview"]
    )

    movies["tags"] = movies["tags"].apply(
        lambda x: " ".join(x)
    )

    final_df = movies[
        [
            "title_x",
            "tags"
        ]
    ].copy()

    final_df.rename(
        columns={
            "title_x": "title"
        },
        inplace=True
    )

    return final_df