from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.document_loader import load_documents


def split_documents(documents):
    """
    Split documents into smaller chunks.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":
    docs = load_documents("data/documents")

    chunks = split_documents(docs)

    print(f"Number of chunks: {len(chunks)}")

    print("\nFirst chunk:\n")
    print(chunks[0].page_content)

    print("\nChunk metadata:\n")
    print(chunks[0].metadata)