
import re
from chatbot import ask_llm


def generate_quiz(topic, number_of_questions=5):
    """Generate MCQs for a study topic."""

    prompt = f"""
You are StudyBuddy AI.

Create exactly {number_of_questions} multiple-choice
questions about: {topic}

Use this exact format:

Q1. Question text
A) Option one
B) Option two
C) Option three
D) Option four
ANSWER: A
EXPLANATION: Short explanation.

Repeat for all questions.

Make questions suitable for college students.
Ensure the answers are accurate.
"""

    return ask_llm(prompt)


def extract_questions(quiz_text):
    """Extract questions, options and answers."""

    blocks = re.split(r"(?=Q\d+\.)", quiz_text)
    questions = []

    for block in blocks:

        question_match = re.search(
            r"Q\d+\.\s*(.*?)(?=\nA\))",
            block,
            re.S
        )

        options = re.findall(
            r"([A-D])\)\s*(.*)",
            block
        )

        answer_match = re.search(
            r"ANSWER:\s*([A-D])",
            block,
            re.I
        )

        explanation_match = re.search(
            r"EXPLANATION:\s*(.*)",
            block,
            re.S | re.I
        )

        if question_match and len(options) == 4 and answer_match:

            questions.append({
                "question": question_match.group(1).strip(),
                "options": options,
                "answer": answer_match.group(1).upper(),
                "explanation": (
                    explanation_match.group(1).strip()
                    if explanation_match else ""
                )
            })

    return questions


def conduct_quiz(quiz_text):
    """Conduct quiz and return the final result."""

    questions = extract_questions(quiz_text)

    if not questions:
        print("Could not read the generated quiz format.")
        return None

    score = 0

    print("\n===== START YOUR QUIZ =====")
    print("Enter A, B, C or D for each question.")

    for number, item in enumerate(questions, start=1):

        print(f"\nQuestion {number}: {item['question']}")

        for letter, option in item["options"]:
            print(f"{letter}) {option}")

        while True:

            choice = input("\nYour answer: ").strip().upper()

            if choice in ("A", "B", "C", "D"):
                break

            print("Please enter A, B, C or D.")

        if choice == item["answer"]:

            print("Correct!")
            score += 1

        else:

            print("Incorrect.")
            print("Correct answer:", item["answer"])

        if item["explanation"]:
            print("Explanation:", item["explanation"])

    total = len(questions)
    percentage = (score / total) * 100

    print("\n===== QUIZ RESULTS =====")
    print("Total questions:", total)
    print("Correct answers:", score)
    print("Incorrect answers:", total - score)
    print(f"Your score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")

    return {
        "total": total,
        "correct": score,
        "percentage": percentage
    }


if __name__ == "__main__":

    topic = input("Enter quiz topic: ").strip()

    if topic:

        quiz = generate_quiz(topic)

        if quiz:
            print("\nGenerated Quiz:")
            print(quiz)
            conduct_quiz(quiz)
