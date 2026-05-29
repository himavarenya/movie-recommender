import pickle


def load_movies():

    movies = pickle.load(
        open(
            "models/movies.pkl",
            "rb"
        )
    )

    return movies