from langchain_huggingface import HuggingFaceEmbeddings


def get_embedding_model():
    """
    Load embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


if __name__ == "__main__":
    embeddings = get_embedding_model()

    text = "What is sociolinguistics?"

    vector = embeddings.embed_query(text)

    print(f"Vector length: {len(vector)}")

    print("\nFirst 10 values:")
    print(vector[:10])