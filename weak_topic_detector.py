
from progress_tracker import load_progress


def detect_weak_topics():
    """Identify topics that need more revision."""

    progress = load_progress()

    print("\n===== WEAK TOPIC DETECTION =====")

    if not progress:
        print("No quiz history available.")
        print("Attempt some quizzes first.")
        return

    topic_scores = {}

    for record in progress:

        topic = record.get("topic", "Unknown")
        percentage = record.get("percentage", 0)

        if topic not in topic_scores:
            topic_scores[topic] = []

        topic_scores[topic].append(percentage)

    weak_topics = []
    strong_topics = []

    for topic, scores in topic_scores.items():

        average = sum(scores) / len(scores)

        if average < 60:
            weak_topics.append((topic, average))

        else:
            strong_topics.append((topic, average))

    print("\nTOPIC PERFORMANCE")
    print("-" * 45)

    for topic, scores in topic_scores.items():

        average = sum(scores) / len(scores)

        print(f"{topic}: {average:.1f}%")

    print("\nTOPICS NEEDING REVISION")
    print("-" * 45)

    if weak_topics:

        for topic, average in weak_topics:

            print(f"\nTopic: {topic}")
            print(f"Average score: {average:.1f}%")
            print("Recommendation: Revise concepts and practise MCQs.")

    else:

        print("No weak topics detected. Keep practising!")

    print("\nSTRONG TOPICS")
    print("-" * 45)

    if strong_topics:

        for topic, average in strong_topics:
            print(f"{topic}: {average:.1f}%")

    else:

        print("Continue practising to improve your scores.")


if __name__ == "__main__":
    detect_weak_topics()
