import os

from langchain_ollama import OllamaLLM

from src.vector_database import load_vector_database


# Local LLM
llm = OllamaLLM(
    model="qwen2.5:3b"
)


def retrieve_documents(query, k=2):
    """
    Retrieve relevant chunks from FAISS.
    """

    vector_database = load_vector_database()

    results = vector_database.similarity_search(
        query,
        k=k
    )

    return results



def is_conversational_query(query):
    """
    Determine whether query is casual
    conversation or document related.
    """

    prompt = f"""
Determine whether this query is casual conversation
or requires searching documents.

Examples:

Hi -> CONVERSATION
Hello -> CONVERSATION
Thanks -> CONVERSATION
How are you? -> CONVERSATION

What is the course description? -> DOCUMENT
Explain sociolinguistics -> DOCUMENT
What are the course contents? -> DOCUMENT


Query:

{query}


Answer ONLY with:

CONVERSATION

or

DOCUMENT
"""


    response = llm.invoke(
        prompt
    )

    return response.strip()



def generate_answer(
    query,
    chat_history=""
):
    """
    Generate answer using retrieved
    documents and local Qwen model.
    """


    query_type = is_conversational_query(
        query
    )


    if query_type == "CONVERSATION":


        prompt = f"""
You are a friendly AI assistant.

Conversation History:

{chat_history}


User:

{query}
"""


        response = llm.invoke(
            prompt
        )


        return response, []



    documents = retrieve_documents(
        query
    )


    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )


    prompt = f"""
You are an AI Knowledge Assistant.

Use the retrieved document context
and conversation history to answer.

Rules:

1. Use document information whenever relevant.

2. If the answer is not present in
the documents say:

"I could not find the answer in the provided documents."


Conversation History:

{chat_history}


Document Context:

{context}


Current Question:

{query}

"""


    response = llm.invoke(
        prompt
    )


    return response, documents




if __name__ == "__main__":


    question = input(
        "Ask a question: "
    )


    answer, sources = generate_answer(
        question
    )


    print("\nAnswer:\n")

    print(answer)


    if sources:

        print("\nSources:\n")


        for i, doc in enumerate(
            sources,
            start=1
        ):

            source_file = os.path.basename(
                doc.metadata.get(
                    "source",
                    "Unknown"
                )
            )


            page_number = (
                doc.metadata.get(
                    "page",
                    0
                ) + 1
            )


            print(
                f"Source {i}"
            )

            print(
                f"File: {source_file}"
            )

            print(
                f"Page: {page_number}"
            )

            print(
                "-" * 50
            )