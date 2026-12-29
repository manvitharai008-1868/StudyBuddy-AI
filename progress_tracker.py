
import json
from pathlib import Path
from datetime import datetime


PROGRESS_FILE = Path("study_progress.json")


def load_progress():
    """Load previously saved quiz progress."""

    if not PROGRESS_FILE.exists():
        return []

    try:
        with PROGRESS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read previous progress.")
        return []


def save_progress(topic, total, correct):
    """Save a completed quiz result."""

    if total <= 0 or correct < 0 or correct > total:
        print("Invalid quiz result.")
        return False

    progress = load_progress()

    percentage = round((correct / total) * 100, 2)

    record = {
        "topic": topic,
        "total_questions": total,
        "correct_answers": correct,
        "percentage": percentage,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    progress.append(record)

    try:
        with PROGRESS_FILE.open("w", encoding="utf-8") as file:
            json.dump(progress, file, indent=4)

        print("Quiz progress saved successfully!")
        return True

    except OSError as error:
        print("Unable to save progress:", error)
        return False


def show_progress():
    """Display the student's quiz history."""

    progress = load_progress()

    print("\n===== STUDY PROGRESS TRACKER =====")

    if not progress:
        print("No quiz progress available yet.")
        return

    total_quizzes = len(progress)

    average = sum(
        item.get("percentage", 0)
        for item in progress
    ) / total_quizzes

    print("Total quizzes attempted:", total_quizzes)
    print(f"Average score: {average:.2f}%")

    print("\nQUIZ HISTORY")
    print("-" * 65)

    for number, item in enumerate(progress, start=1):

        print(f"\nQuiz {number}")
        print("Topic:", item.get("topic", "Unknown"))
        print(
            "Score:",
            f"{item.get('correct_answers', 0)}/"
            f"{item.get('total_questions', 0)}"
        )
        print("Percentage:", item.get("percentage", 0), "%")
        print("Date:", item.get("date", "Unknown"))


if __name__ == "__main__":
    show_progress()
