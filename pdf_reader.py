
from pypdf import PdfReader
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """
    Extract text from an uploaded PDF document.
    """

    try:
        file_path = Path(pdf_path)

        if not file_path.exists():
            print("Error: PDF file not found.")
            return None

        if file_path.suffix.lower() != ".pdf":
            print("Error: Please select a PDF file.")
            return None

        reader = PdfReader(str(file_path))

        if reader.is_encrypted:
            print("Error: This PDF is password protected.")
            return None

        extracted_text = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text()

            if text:
                extracted_text.append(text)

        complete_text = "\n".join(extracted_text).strip()

        if not complete_text:
            print("No readable text found in this PDF.")
            print("It may be a scanned document.")
            return None

        print("\nPDF successfully processed!")
        print("Total pages:", len(reader.pages))
        print("Extracted characters:", len(complete_text))

        return complete_text

    except Exception as error:
        print("PDF extraction error:", type(error).__name__)
        return None


def upload_pdf():
    print("\n===== STUDYBUDDY AI PDF UPLOAD =====")

    pdf_path = input(
        "Enter the full path of your PDF file: "
    ).strip().strip('"')

    return extract_text_from_pdf(pdf_path)


if __name__ == "__main__":
    extracted_text = upload_pdf()

    if extracted_text:
        print("\nPDF TEXT PREVIEW")
        print("=" * 50)
        print(extracted_text[:1500])
        print("=" * 50)
