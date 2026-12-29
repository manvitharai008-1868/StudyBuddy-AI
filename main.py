
# ==========================================
# STUDYBUDDY AI
# Intelligent AI Study Assistant
# ==========================================

from chatbot import get_study_answer
from config import validate_config

from quiz import generate_quiz, conduct_quiz

from flashcards import (
    generate_flashcards,
    practice_flashcards
)

from summarizer import summarize_notes
from pdf_qa import start_pdf_chat
from pdf_summarizer import summarize_pdf

from file_manager import save_study_material
from library import view_saved_materials

from progress_tracker import save_progress, show_progress
from weak_topic_detector import detect_weak_topics
from revision_recommender import generate_revision_plan


SUBJECTS = [
    "Python",
    "DBMS",
    "Data Structures",
    "Artificial Intelligence",
    "Machine Learning",
    "Computer Networks",
    "General"
]


# ==========================================
# MAIN MENU
# ==========================================

def display_menu():

    print("\n" + "=" * 60)
    print("                 STUDYBUDDY AI")
    print("          Your Intelligent Study Assistant")
    print("=" * 60)

    print("\n1. AI Study Chatbot")
    print("2. AI Interactive Quiz Generator")
    print("3. AI Flashcard Generator and Practice")
    print("4. AI Notes Summarizer")
    print("5. Ask Multiple Questions from PDF")
    print("6. PDF Notes Summarizer")
    print("7. View Saved Study Materials")
    print("8. View Study Progress")
    print("9. Weak Topic Detection")
    print("10. Personalized Revision Plan")
    print("11. Exit")

    print("=" * 60)


# ==========================================
# SUBJECT SELECTION
# ==========================================

def choose_subject():

    print("\nSELECT YOUR SUBJECT")

    for number, subject in enumerate(SUBJECTS, start=1):
        print(f"{number}. {subject}")

    while True:

        choice = input("\nEnter subject number: ").strip()

        if choice.isdigit():

            number = int(choice)

            if 1 <= number <= len(SUBJECTS):
                return SUBJECTS[number - 1]

        print("Invalid choice. Please try again.")


# ==========================================
# SAVE STUDY MATERIAL
# ==========================================

def ask_to_save(content, category):

    choice = input(
        "\nDo you want to save this material? (yes/no): "
    ).strip().lower()

    if choice in ("yes", "y"):
        save_study_material(content, category)

    else:
        print("Material was not saved.")


# ==========================================
# FEATURE 1: AI CHATBOT
# ==========================================

def study_chatbot():

    print("\n===== AI STUDY CHATBOT =====")

    subject = choose_subject()
    history = []

    print("\nAsk your questions.")
    print("Type /quit to return to the main menu.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "/quit":
            break

        if not question:
            print("Please enter a question.")
            continue

        print("\nStudyBuddy AI is thinking...")

        answer = get_study_answer(
            question,
            subject,
            "ON",
            history[-6:]
        )

        if answer:

            print("\nStudyBuddy AI:")
            print(answer)

            history.append("Student: " + question)
            history.append("StudyBuddy AI: " + answer)


# ==========================================
# FEATURE 2: QUIZ
# ==========================================

def quiz_generator():

    print("\n===== AI INTERACTIVE QUIZ =====")

    topic = input("Enter quiz topic: ").strip()

    if not topic:
        print("Please enter a topic.")
        return

    print("\nGenerating your quiz...")

    result = generate_quiz(topic)

    if not result:
        print("Unable to generate quiz.")
        return

    print("\nYOUR GENERATED QUIZ")
    print("=" * 50)
    print(result)
    print("=" * 50)

    ask_to_save(result, topic + "_Quiz")

    choice = input(
        "\nDo you want to attempt this quiz? (yes/no): "
    ).strip().lower()

    if choice in ("yes", "y"):

        quiz_result = conduct_quiz(result)

        if quiz_result:

            save_progress(
                topic,
                quiz_result["total"],
                quiz_result["correct"]
            )


# ==========================================
# FEATURE 3: FLASHCARDS
# ==========================================

def flashcard_generator():

    print("\n===== AI FLASHCARD GENERATOR =====")

    topic = input("Enter flashcard topic: ").strip()

    if not topic:
        print("Please enter a topic.")
        return

    print("\nGenerating flashcards...")

    result = generate_flashcards(topic)

    if result:

        print("\nYOUR FLASHCARDS")
        print("=" * 50)
        print(result)
        print("=" * 50)

        ask_to_save(result, topic + "_Flashcards")

        choice = input(
            "\nDo you want to practise these flashcards? (yes/no): "
        ).strip().lower()

        if choice in ("yes", "y"):
            practice_flashcards(result)


# ==========================================
# FEATURE 4: NOTES SUMMARIZER
# ==========================================

def notes_summarizer():

    print("\n===== AI NOTES SUMMARIZER =====")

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
        print("Please enter some notes.")
        return

    print("\nGenerating your summary...")

    result = summarize_notes(notes)

    if result:

        print("\nYOUR STUDY NOTES SUMMARY")
        print(result)

        ask_to_save(result, "Notes_Summary")


# ==========================================
# FEATURE 5: PDF CHAT
# ==========================================

def pdf_question_answering():

    start_pdf_chat()


# ==========================================
# FEATURE 6: PDF SUMMARIZER
# ==========================================

def pdf_summarizer_menu():

    print("\n===== PDF NOTES SUMMARIZER =====")

    pdf_path = input(
        "Enter your PDF file path: "
    ).strip().strip('"')

    if not pdf_path:
        print("Please enter a PDF path.")
        return

    summary = summarize_pdf(pdf_path)

    if summary:

        print("\n===== YOUR PDF SUMMARY =====")
        print(summary)

        ask_to_save(summary, "PDF_Summary")


# ==========================================
# FEATURE 7: LIBRARY
# ==========================================

def study_materials_library():

    view_saved_materials()


# ==========================================
# FEATURE 8: PROGRESS
# ==========================================

def study_progress():

    show_progress()


# ==========================================
# FEATURE 9: WEAK TOPIC DETECTION
# ==========================================

def weak_topics():

    detect_weak_topics()


# ==========================================
# FEATURE 10: REVISION PLAN
# ==========================================

def personalized_revision():

    generate_revision_plan()


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    try:
        validate_config()

    except ValueError as error:

        print("\nConfiguration Error:", error)
        return

    print("\nWelcome to StudyBuddy AI!")
    print("Your personal AI-powered learning assistant.")

    while True:

        display_menu()

        choice = input(
            "\nSelect an option (1-11): "
        ).strip()

        if choice == "1":
            study_chatbot()

        elif choice == "2":
            quiz_generator()

        elif choice == "3":
            flashcard_generator()

        elif choice == "4":
            notes_summarizer()

        elif choice == "5":
            pdf_question_answering()

        elif choice == "6":
            pdf_summarizer_menu()

        elif choice == "7":
            study_materials_library()

        elif choice == "8":
            study_progress()

        elif choice == "9":
            weak_topics()

        elif choice == "10":
            personalized_revision()

        elif choice == "11":

            print("\nThank you for using StudyBuddy AI!")
            print("Keep learning. Keep growing!")
            break

        else:

            print("\nInvalid choice.")
            print("Please select a number between 1 and 11.")


if __name__ == "__main__":
    main()
