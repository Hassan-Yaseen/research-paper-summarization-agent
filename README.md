# research-paper-summarization-agent
An AI-powered research paper summarization agent built with Python, Streamlit, and Gemini AI.

# 📄 Research Paper Summarization Agent

## Overview

The Research Paper Summarization Agent is an AI-powered academic assistant developed using Python, Streamlit, and Google's Gemini Large Language Model. The system automatically analyzes research papers and generates concise, structured summaries to help students and researchers quickly understand the core ideas of scientific literature.

Unlike traditional summarization tools, the proposed agent adapts its output according to the type of research paper. It generates only the relevant sections, making it suitable for experimental, theoretical, review, survey, and system design papers.

---

## Features

* Upload research papers in PDF format
* Automatic text extraction from PDF documents
* AI-powered adaptive research paper summarization
* Generates structured summaries with relevant sections
* Supports different research paper types
* Download generated summaries as text files
* Simple and user-friendly Streamlit interface

---

## System Workflow

```
User Uploads PDF
        │
        ▼
PDF Text Extraction
        │
        ▼
Gemini AI Analysis
        │
        ▼
Adaptive Structured Summary
        │
        ▼
Display & Download Summary
```

---

## Technologies Used

* Python
* Streamlit
* Google Gemini API
* PyPDF
* python-dotenv

---

## Project Structure

```
research-paper-summarization-agent/
│
├── app.py
├── pdf_reader.py
├── summarizer.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/research-paper-summarization-agent.git
cd research-paper-summarization-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add your Gemini API key:

```
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Running the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open automatically in your default web browser.

---

## Generated Summary Structure

The AI agent dynamically generates a structured summary containing the relevant sections for each paper:

* Paper Type
* Research Objective
* Methodology / Proposed Approach
* Experimental Setup / Dataset (when applicable)
* Main Findings / Results (when applicable)
* Key Contributions
* Limitations
* Conclusion

---

## Future Enhancements

* Multi-document summarization
* Research paper comparison
* Keyword extraction
* Citation generation
* Interactive question-answering over research papers

---

## Author

Developed as a semester project for the Artificial Intelligence course.
