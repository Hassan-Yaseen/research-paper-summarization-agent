import streamlit as st

from pdf_reader import extract_text_from_pdf
from summarizer import summarize_paper

st.set_page_config(
    page_title="Research Paper Summarization Agent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Research Paper Summarization Agent")

st.write(
    "Upload a research paper PDF and generate a structured summary using Gemini AI."
)

uploaded_file = st.file_uploader(
    "Upload Research Paper",
    type=["pdf"]
)

if uploaded_file:

    with st.spinner("Extracting text from PDF..."):

        paper_text = extract_text_from_pdf(uploaded_file)

    st.success("PDF uploaded successfully!")

    st.write(f"Extracted {len(paper_text)} characters.")

    if st.button("Generate Summary"):

        with st.spinner("Analyzing paper..."):

            summary = summarize_paper(paper_text)

        st.subheader("Generated Summary")

        st.markdown(summary)
        st.download_button(
    label="📥 Download Summary",
    data=summary,
    file_name="research_summary.txt",
    mime="text/plain"
)