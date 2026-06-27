from langchain_community.vectorstores import FAISS

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model


VECTOR_DB_PATH = "vectorstore/faiss_index"


def create_vector_database(folder_path):
    """
    Create FAISS vector database from documents.
    """

    documents = load_documents(folder_path)

    chunks = split_documents(documents)

    embeddings = get_embedding_model()

    vector_database = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vector_database


def save_vector_database(vector_database):
    """
    Save FAISS database to disk.
    """

    vector_database.save_local(VECTOR_DB_PATH)


def load_vector_database():
    """
    Load FAISS database from disk.
    """

    embeddings = get_embedding_model()

    vector_database = FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_database


if __name__ == "__main__":

    vector_database = create_vector_database(
        "data/documents"
    )

    save_vector_database(vector_database)

    print("FAISS database saved successfully!")

    print(
        f"Number of vectors: {vector_database.index.ntotal}"
    )