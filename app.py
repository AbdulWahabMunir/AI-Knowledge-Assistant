import os
import streamlit as st

from src.rag_pipeline import generate_answer

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 AI Knowledge Assistant")

st.write(
    "Ask questions about your uploaded documents."
)

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):
        st.markdown(
            message["content"]
        )

question = st.chat_input(
    "Ask a question..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    chat_history = ""

    for message in st.session_state.messages:

        chat_history += (
            f"{message['role']}: "
            f"{message['content']}\n"
        )

    with st.spinner(
        "Searching documents..."
    ):

        answer, sources = generate_answer(
            question,
            chat_history
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):

        st.markdown(answer)

        if sources:

            st.markdown("### Sources")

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

                st.markdown(
                    f"**Source {i}:** "
                    f"{source_file} "
                    f"(Page {page_number})"
                )