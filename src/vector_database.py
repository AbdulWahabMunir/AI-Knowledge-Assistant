from langchain_community.vectorstores import FAISS

from document_loader import load_pdf
from text_splitter import split_documents
from embeddings import get_embedding_model


def create_vector_database(file_path):
    """
    Create FAISS vector database from documents.
    """

    documents = load_pdf(file_path)

    chunks = split_documents(documents)

    embeddings = get_embedding_model()

    vector_database = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vector_database


if __name__ == "__main__":

    vector_database = create_vector_database(
        "data/documents/sample.pdf"
    )

    print("FAISS database created successfully!")

    print(
        f"Number of vectors: {vector_database.index.ntotal}"
    )