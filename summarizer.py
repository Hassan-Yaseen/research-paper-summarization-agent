import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def summarize_paper(text):
    prompt = f"""
You are an expert Academic Research Assistant.

Your task is to analyze the uploaded research paper and generate a concise, structured summary.

Instructions:
- First identify the type of paper: experimental, theoretical, review, survey, system design, or case study.
- Do NOT force irrelevant sections.
- Do NOT hallucinate missing information.
- If experimental details or datasets are not clearly mentioned, do not invent them.
- Keep the summary useful for quick literature review.
- Use clear academic language.
- Use bullet points where appropriate.
- Keep the entire summary under 700 words.

Generate the summary using this structure:

## Paper Type
Mention the type of paper in 1 sentence.

## Research Objective
Explain the main goal of the paper in 2-3 sentences.

## Methodology / Proposed Approach
Summarize the main idea, framework, algorithm, or methodology proposed by the authors.
Use 3-5 concise bullet points.

## Experimental Setup / Dataset
Include this section ONLY if the paper contains experiments, datasets, benchmarks, or evaluation setup.
If not available, omit this section completely.

## Main Findings / Results
Summarize the most important findings or outcomes.
Use 3-5 concise bullet points.

## Key Contributions
List the major contributions of the paper.
Use 3-5 concise bullet points.

## Limitations
List the key limitations mentioned or clearly implied by the paper.
Use maximum 3 bullet points.

## Conclusion
Provide a short final summary of the paper's importance in 2-3 sentences.

Research Paper:

{text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text