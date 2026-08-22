from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "all-MiniLM-L6-v2"


class SemanticMatcher:
    """Calculate semantic similarity between text strings."""

    def __init__(self) -> None:
        self.model = SentenceTransformer(MODEL_NAME)

    def similarity(self, text_a: str, text_b: str) -> float:
        """Return similarity between two pieces of text as a percentage."""

        if not isinstance(text_a, str) or not isinstance(text_b, str):
            raise TypeError("Both inputs must be strings.")

        if not text_a.strip() or not text_b.strip():
            raise ValueError("Both inputs must contain text.")

        embeddings = self.model.encode(
            [text_a, text_b],
            normalize_embeddings=True,
        )

        similarity_score = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]],
        )[0][0]

        return round(float(similarity_score * 100), 2)