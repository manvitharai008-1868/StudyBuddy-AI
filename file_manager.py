
from pathlib import Path
from datetime import datetime


def save_study_material(content, category):
    """Save generated study material into a text file."""

    if not content or not content.strip():
        print("Nothing to save.")
        return None

    output_folder = Path("study_materials")
    output_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_category = "".join(
        character if character.isalnum() else "_"
        for character in category
    )

    filename = f"{safe_category}_{timestamp}.txt"
    file_path = output_folder / filename

    try:
        file_path.write_text(content, encoding="utf-8")

        print("\nStudy material saved successfully!")
        print("File location:", file_path.resolve())

        return str(file_path)

    except OSError as error:
        print("Unable to save file:", error)
        return None
