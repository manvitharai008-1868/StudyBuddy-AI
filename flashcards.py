
from chatbot import ask_llm
import re


def generate_flashcards(topic, number_of_cards=5):
    """Generate study flashcards."""

    prompt = f"""
You are StudyBuddy AI.

Create exactly {number_of_cards} flashcards about: {topic}

Use this format for every card:

CARD 1
FRONT: Write a short question.
BACK: Write a clear and simple answer.

CARD 2
FRONT: Write a short question.
BACK: Write a clear and simple answer.

Continue until all cards are generated.

Include important definitions and concepts.
Use simple English.
"""

    return ask_llm(prompt)


def extract_flashcards(text):
    """Extract front and back of each flashcard."""

    cards = []
    blocks = re.split(r"(?=CARD\s+\d+)", text, flags=re.I)

    for block in blocks:
        front = re.search(
            r"FRONT:\s*(.*?)(?=\nBACK:)",
            block,
            re.S | re.I
        )

        back = re.search(
            r"BACK:\s*(.*)",
            block,
            re.S | re.I
        )

        if front and back:
            cards.append({
                "front": front.group(1).strip(),
                "back": back.group(1).strip()
            })

    return cards


def practice_flashcards(text):
    """Allow students to practise generated flashcards."""

    cards = extract_flashcards(text)

    if not cards:
        print("Could not read the flashcard format.")
        return

    print("\n===== FLASHCARD PRACTICE =====")

    for index, card in enumerate(cards, start=1):

        print(f"\nCard {index} of {len(cards)}")
        print("\nQUESTION:")
        print(card["front"])

        input("\nPress Enter to reveal the answer...")

        print("\nANSWER:")
        print(card["back"])

        input("\nPress Enter for the next card...")

    print("\n===== PRACTICE COMPLETED =====")
    print("Cards practised:", len(cards))


if __name__ == "__main__":

    topic = input("Enter a flashcard topic: ").strip()

    if topic:
        result = generate_flashcards(topic)

        if result:
            print("\nGENERATED FLASHCARDS")
            print(result)

            practice_flashcards(result)
