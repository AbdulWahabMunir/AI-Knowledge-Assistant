from langchain_community.document_loaders import PyPDFLoader
import os


def load_documents(folder_path):
    """
    Load all PDFs from a folder.
    """

    documents = []

    for file_name in os.listdir(folder_path):

        if file_name.endswith(".pdf"):

            file_path = os.path.join(
                folder_path,
                file_name
            )

            loader = PyPDFLoader(file_path)

            docs = loader.load()

            documents.extend(docs)

    return documents


if __name__ == "__main__":

    docs = load_documents(
        "data/documents"
    )

    print(
        f"Total pages loaded: {len(docs)}"
    )

    print("\nFirst page content:\n")

    print(
        docs[0].page_content[:500]
    )