from typing import List

from sentence_transformers import SentenceTransformer


class EmbeddingGenerator:

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2"
    ):
        self.model = SentenceTransformer(model_name)

    def generate_embedding(self, text: str) -> List[float]:

        if not text:
            return []

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        return embedding.tolist()

    def generate_embeddings(
        self,
        texts: List[str]
    ) -> List[List[float]]:

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        return embeddings.tolist()

    def cosine_ready_embedding(self, text: str):

        return self.generate_embedding(text)


if __name__ == "__main__":

    generator = EmbeddingGenerator()

    text = """
    This contract is between ABC Company and XYZ Company.
    Payment shall be made within thirty days.
    """

    embedding = generator.generate_embedding(text)

    print(f"Embedding Length : {len(embedding)}")

    print(embedding[:10])