import streamlit as st

from utils import (
    extract_text_from_pdf,
    beginner_mode,
    intermediate_mode,
    exam_notes,
    five_mark_answer,
    quiz_generator
)

st.set_page_config(
    page_title="Course Content Simplification Agent",
    layout="wide"
)

st.title("📚 Course Content Simplification Agent")

st.markdown(
    "Upload educational PDFs and simplify academic content."
)

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

mode = st.selectbox(
    "Select Mode",
    [
        "Beginner",
        "Intermediate",
        "Exam Notes",
        "5 Mark Answer",
        "Quiz Questions"
    ]
)

if uploaded_file:

    text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Content Preview")

    st.text_area(
        "Preview",
        text[:3000],
        height=300
    )

    if st.button("Generate"):

        with st.spinner("Processing..."):

            if mode == "Beginner":
                output = beginner_mode(text)

            elif mode == "Intermediate":
                output = intermediate_mode(text)

            elif mode == "Exam Notes":
                output = exam_notes(text)

            elif mode == "5 Mark Answer":
                output = five_mark_answer(text)

            else:
                output = quiz_generator()

        st.success("Generated Successfully")

        st.subheader("Output")

        st.write(output)

        st.download_button(
            "Download Output",
            output,
            file_name="generated_output.txt"
        )