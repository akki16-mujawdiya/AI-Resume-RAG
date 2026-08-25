

import streamlit as st

from rag_pipeline import ask_question


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Assistant",
    page_icon="🤖"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🤖 AI Resume Assistant")

st.write(
    "Ask questions about the candidates and their resumes."
)


# --------------------------------------------------
# QUESTION
# --------------------------------------------------

question = st.text_input(
    "Enter your resume question:"
)


# --------------------------------------------------
# SEARCH BUTTON
# --------------------------------------------------

if st.button("🔍 Search"):

    if question.strip() != "":

        with st.spinner(
            "Searching resumes and generating answer..."
        ):

            answer = ask_question(question)

        st.subheader("AI Answer")

        st.write(answer)

    else:

        st.warning(
            "Please enter a question."
        )