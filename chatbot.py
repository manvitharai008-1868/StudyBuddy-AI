
# StudyBuddy AI - Gemini API Connection

from google import genai
from google.genai import errors

from config import API_KEY, MODEL_NAME
from prompts import create_prompt


def ask_llm(prompt):
    """
    Send a prompt to Gemini and return its response.
    """

    try:
        client = genai.Client(api_key=API_KEY)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        print("StudyBuddy AI could not generate a response.")
        return None

    except errors.APIError as error:
        print("\nGemini API Error!")
        print("Error details:", repr(error))
        return None

    except (ConnectionError, TimeoutError) as error:
        print("\nNetwork connection problem.")
        print("Error details:", repr(error))
        return None

    except Exception as error:
        print("\nUnexpected error occurred.")
        print("Error type:", type(error).__name__)
        print("Error details:", repr(error))
        return None


def get_study_answer(question, subject, example_mode, history):
    """
    Prepare a study prompt and get the AI answer.
    """

    prompt = create_prompt(
        question,
        subject,
        example_mode,
        history
    )

    return ask_llm(prompt)
