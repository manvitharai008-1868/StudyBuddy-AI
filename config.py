
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Read API key and model name
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")


def validate_config():
    """Check whether required configuration is available."""

    if not API_KEY:
        raise ValueError(
            "Gemini API key is missing. Please check your .env file."
        )

    if not MODEL_NAME:
        raise ValueError(
            "Gemini model name is missing. Please check your .env file."
        )

    return True
