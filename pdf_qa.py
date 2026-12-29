
from pdf_reader import extract_text_from_pdf
from chatbot import ask_llm
from retriever import (
    split_text_into_chunks,
    retrieve_relevant_chunks
)


class PDFStudyChat:
    """Chat with a PDF without loading it again for every question."""

    def __init__(self, pdf_path):

        self.pdf_path = pdf_path
        self.chunks = []

        print("\nLoading PDF...")

        notes = extract_text_from_pdf(pdf_path)

        if notes:
            self.chunks = split_text_into_chunks(notes)
            print("PDF loaded successfully!")
            print("Total text chunks:", len(self.chunks))
        else:
            print("Unable to load PDF.")

    def ask(self, question):

        if not self.chunks:
            return "No readable PDF content available."

        relevant_chunks = retrieve_relevant_chunks(
            question,
            self.chunks,
            top_k=4
        )

        if not relevant_chunks:
            return (
                "I could not find relevant information "
                "in this PDF for your question."
            )

        context = "\n\n".join(relevant_chunks)

        prompt = f"""
You are StudyBuddy AI.

Answer the student's question using the PDF content.

RULES:
1. Use the PDF as your main source.
2. Explain concepts in simple English.
3. Give examples wherever useful.
4. Do not invent facts.
5. If the answer is not available in the provided
   content, clearly mention that.

PDF CONTENT:
{context}

STUDENT QUESTION:
{question}

Give a clear, organized answer.
"""

        return ask_llm(prompt)


def start_pdf_chat():

    print("\n===== STUDYBUDDY AI PDF CHAT =====")

    pdf_path = input(
        "Enter your PDF file path: "
    ).strip().strip('"')

    if not pdf_path:
        print("Please enter a PDF path.")
        return

    pdf_chat = PDFStudyChat(pdf_path)

    if not pdf_chat.chunks:
        return

    print("\nYou can now ask multiple questions about this PDF.")
    print("Type /quit to return to the main menu.")

    while True:

        question = input("\nYour question: ").strip()

        if question.lower() == "/quit":
            print("Leaving PDF Chat...")
            break

        if not question:
            print("Please enter a question.")
            continue

        print("\nStudyBuddy AI is thinking...")

        answer = pdf_chat.ask(question)

        if answer:
            print("\n===== AI ANSWER =====")
            print(answer)


if __name__ == "__main__":
    start_pdf_chat()
