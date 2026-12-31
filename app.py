"""Bonus Feature: Streamlit Web Interface for the Plagiarism Detector.

Run with:
    streamlit run app.py
"""

import os
import tempfile

import streamlit as st

from main import compare_documents
from report import save_bar_chart


def _save_uploaded_file(uploaded_file) -> str:
    """Save a Streamlit uploaded file to a temporary path and return it."""
    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getbuffer())
        return tmp.name


def main() -> None:
    """Render the Streamlit web interface for document similarity checks."""
    st.set_page_config(page_title="Plagiarism Detector", layout="centered")
    st.title("Text Similarity & Plagiarism Detector")
    st.write("Upload two documents (`.txt`, `.pdf`, `.docx`) or paste text directly.")

    mode = st.radio("Input method:", ["Upload files", "Paste text"], horizontal=True)

    doc_a_input = None
    doc_b_input = None
    temp_files = []

    if mode == "Upload files":
        col1, col2 = st.columns(2)
        with col1:
            file_a = st.file_uploader("Document A", type=["txt", "pdf", "docx"])
        with col2:
            file_b = st.file_uploader("Document B", type=["txt", "pdf", "docx"])

        if file_a and file_b:
            doc_a_input = _save_uploaded_file(file_a)
            doc_b_input = _save_uploaded_file(file_b)
            temp_files.extend([doc_a_input, doc_b_input])
    else:
        col1, col2 = st.columns(2)
        with col1:
            doc_a_input = st.text_area("Document A text", height=200)
        with col2:
            doc_b_input = st.text_area("Document B text", height=200)

    if st.button("Compare Documents", type="primary"):
        if not doc_a_input or not doc_b_input:
            st.warning("Please provide both Document A and Document B.")
            return

        result = compare_documents(doc_a_input, doc_b_input)

        # Clean up temporary uploaded files
        for path in temp_files:
            if os.path.isfile(path):
                os.remove(path)

        score = result["score"]
        verdict = result["verdict"]

        st.divider()
        col_m1, col_m2, col_m3 = st.columns(3)
        col_m1.metric("Overall Score", f"{score:.1f}%")
        col_m2.metric("Cosine Similarity", f"{result['cosine']:.2f}")
        col_m3.metric("Jaccard Similarity", f"{result['jaccard']:.2f}")

        if verdict == "High":
            st.error(f"Verdict: **{verdict}** (Likely plagiarism)")
        elif verdict == "Medium":
            st.warning(f"Verdict: **{verdict}** (Check by hand)")
        else:
            st.success(f"Verdict: **{verdict}** (Likely original)")

        st.subheader(f"Matched Passages ({len(result['passages'])})")
        if result["passages"]:
            for idx, item in enumerate(result["passages"], start=1):
                with st.expander(f"Match #{idx}"):
                    st.markdown(f"**Matched stems:** `{item['passage']}`")
                    st.markdown(f"**Document A:** {item['sentence_a']}")
                    st.markdown(f"**Document B:** {item['sentence_b']}")
        else:
            st.info("No matching passages of 5 or more consecutive stemmed words found.")

        chart_path = save_bar_chart(
            ["Compared Pair"],
            [score],
            output_path="web_chart.png",
            title="Document Similarity Score",
        )
        st.image(chart_path, caption="Similarity Score Chart")


if __name__ == "__main__":
    main()
