import os
import pickle
import numpy as np
import faiss

from src.preprocess import preprocess
from sentence_transformers import SentenceTransformer


def main():

    print("=" * 50)
    print("MOVIE RECOMMENDER TRAINING")
    print("=" * 50)

    print("\n[1] Loading dataset...")

    movies = preprocess()

    print(f"Dataset Shape: {movies.shape}")

    print("\n[2] Loading pretrained model...")

    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Model loaded successfully!")

    print("\n[3] Generating embeddings...")

    embeddings = model.encode(
        movies["tags"].tolist(),
        show_progress_bar=True,
        convert_to_numpy=True
    )

    embeddings = embeddings.astype("float32")

    print(f"Embeddings Shape: {embeddings.shape}")

    print("\n[4] Creating models folder...")

    os.makedirs(
        "models",
        exist_ok=True
    )

    print("\n[5] Saving embeddings...")

    np.save(
        "models/embeddings.npy",
        embeddings
    )

    print("\n[6] Creating FAISS index...")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        embeddings
    )

    print("\n[7] Saving FAISS index...")

    faiss.write_index(
        index,
        "models/faiss_index.bin"
    )

    print("\n[8] Saving movie dataframe...")

    with open(
        "models/movies.pkl",
        "wb"
    ) as f:

        pickle.dump(
            movies,
            f
        )

    print("\n" + "=" * 50)
    print("TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 50)


if __name__ == "__main__":
    main()