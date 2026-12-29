
from pdf_reader import extract_text_from_pdf
from chatbot import ask_llm


def summarize_pdf(pdf_path):
    """Extract PDF content and generate a detailed study summary."""

    print("\nReading your PDF...")

    pdf_text = extract_text_from_pdf(pdf_path)

    if not pdf_text:
        print("Unable to extract text from PDF.")
        return None

    print("\nGenerating detailed study notes...")

    prompt = f"""
You are StudyBuddy AI, an intelligent college study assistant.

Analyze the following PDF content and create detailed study notes.

Use this structure:

1. Chapter Overview
2. Introduction
3. Important Topics
4. Detailed Explanation of Each Topic
5. Important Definitions
6. Examples
7. Key Points to Remember
8. Quick Revision Notes
9. Conclusion

Instructions:
- Use simple English.
- Explain technical concepts step by step.
- Include examples wherever useful.
- Do not invent information.
- Cover all important topics from the PDF.
- Organize the answer with headings and bullet points.

PDF CONTENT:
{pdf_text[:25000]}
"""

    result = ask_llm(prompt)

    if result:
        return result

    print("Unable to generate PDF summary.")
    return None


if __name__ == "__main__":

    print("\n===== STUDYBUDDY AI PDF SUMMARIZER =====")

    pdf_path = input(
        "Enter your PDF file path: "
    ).strip().strip('"')

    if pdf_path:

        summary = summarize_pdf(pdf_path)

        if summary:

            print("\n===== YOUR PDF STUDY NOTES =====")
            print("=" * 60)
            print(summary)
            print("=" * 60)
