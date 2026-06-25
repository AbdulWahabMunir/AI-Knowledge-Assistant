from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):
    """
    Loads a PDF file and extracts text from it.
    """

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    return documents



if __name__ == "__main__":
    file_path = "data/documents/sample.pdf"

    docs = load_pdf(file_path)

    print(f"Number of pages: {len(docs)}")

    print("\n--- PAGE 1 INFO ---")
    print(f"Characters extracted: {len(docs[0].page_content)}")

    print("\nExtracted Text:")
    print(repr(docs[0].page_content[:500]))