
from progress_tracker import load_progress


def generate_revision_plan():
    """Create a revision plan based on quiz performance."""

    progress = load_progress()

    print("\n===== PERSONALIZED REVISION PLAN =====")

    if not progress:
        print("No quiz history found.")
        print("Attempt quizzes to receive revision recommendations.")
        return

    topic_data = {}

    for record in progress:

        topic = record.get("topic", "Unknown")
        percentage = record.get("percentage", 0)

        if topic not in topic_data:
            topic_data[topic] = []

        topic_data[topic].append(percentage)

    performance = []

    for topic, scores in topic_data.items():

        average = sum(scores) / len(scores)

        performance.append((topic, average))

    performance.sort(key=lambda item: item[1])

    print("\nYOUR REVISION PRIORITIES")
    print("-" * 50)

    for number, (topic, average) in enumerate(
        performance, start=1
    ):

        if average < 40:
            priority = "HIGH"
            action = "Revise fundamentals and solve basic questions."

        elif average < 60:
            priority = "MEDIUM"
            action = "Review concepts and practise more MCQs."

        elif average < 80:
            priority = "NORMAL"
            action = "Revise key points and solve practice questions."

        else:
            priority = "LOW"
            action = "Maintain your understanding with regular revision."

        print(f"\n{number}. {topic}")
        print(f"Average Score: {average:.1f}%")
        print(f"Revision Priority: {priority}")
        print(f"Recommendation: {action}")

    print("\n===== SUGGESTED STUDY ORDER =====")

    for number, (topic, average) in enumerate(
        performance, start=1
    ):
        print(f"{number}. Revise {topic}")

    print("\nKeep practising and track your improvement!")


if __name__ == "__main__":
    generate_revision_plan()
