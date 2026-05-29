import pickle
import numpy as np
import faiss


class MovieRecommender:

    def __init__(self):

        with open(
            "models/movies.pkl",
            "rb"
        ) as f:

            self.movies = pickle.load(f)

        self.embeddings = np.load(
            "models/embeddings.npy"
        )

        self.index = faiss.read_index(
            "models/faiss_index.bin"
        )

    def recommend(
        self,
        movie_title,
        top_k=10
    ):

        movie_idx = self.movies[
            self.movies["title"].str.lower()
            ==
            movie_title.lower()
        ].index

        if len(movie_idx) == 0:
            return []

        movie_idx = movie_idx[0]

        query_vector = np.array(
            [self.embeddings[movie_idx]],
            dtype="float32"
        )

        distances, indices = self.index.search(
            query_vector,
            top_k + 1
        )

        recommendations = []

        for dist, idx in zip(
            distances[0][1:],
            indices[0][1:]
        ):

            similarity = round(
    float((1 / (1 + dist)) * 100),
    2
)

            recommendations.append(
                (
                    self.movies.iloc[idx]["title"],
                    similarity
                )
            )

        return recommendations