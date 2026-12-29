
from chatbot import ask_llm


def summarize_notes(notes):
    """Summarize study notes using Gemini."""

    prompt = f"""
You are StudyBuddy AI, an intelligent study assistant.

Summarize the following study notes.

Follow this structure:

1. Overview
2. Important Topics
3. Key Definitions
4. Important Points
5. Simple Examples
6. Quick Revision Notes
7. Conclusion

Use simple English.
Explain difficult concepts clearly.
Do not remove important information.
Do not invent facts that are not in the notes.

STUDY NOTES:
{notes}
"""

    return ask_llm(prompt)


def start_summarizer():
    print("\n===== STUDYBUDDY AI NOTES SUMMARIZER =====")
    print("Enter your study notes.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    notes = "\n".join(lines).strip()

    if not notes:
        print("Please enter some study notes.")
        return

    print("\nGenerating your summary...")

    result = summarize_notes(notes)

    if result:
        print("\nYOUR STUDY NOTES SUMMARY")
        print("=" * 60)
        print(result)
        print("=" * 60)


if __name__ == "__main__":
    start_summarizer()
