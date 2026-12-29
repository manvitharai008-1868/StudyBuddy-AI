
from pathlib import Path


def view_saved_materials():
    """Display all saved study materials."""

    folder = Path("study_materials")

    print("\n===== STUDY MATERIALS LIBRARY =====")

    if not folder.exists():
        print("No saved materials found.")
        return

    files = sorted(folder.glob("*.txt"))

    if not files:
        print("Your library is empty.")
        return

    for number, file_path in enumerate(files, start=1):
        print(f"{number}. {file_path.name}")

    choice = input(
        "\nEnter file number to open, or 0 to return: "
    ).strip()

    if not choice.isdigit():
        print("Invalid selection.")
        return

    number = int(choice)

    if number == 0:
        return

    if number < 1 or number > len(files):
        print("File not found.")
        return

    selected_file = files[number - 1]

    try:
        content = selected_file.read_text(encoding="utf-8")

        print("\n===== SAVED STUDY MATERIAL =====")
        print(content)
        print("=" * 50)

    except OSError as error:
        print("Unable to open file:", error)
