
from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)

print("\nAVAILABLE GEMINI MODELS")
print("=" * 50)

try:
    for model in client.models.list():
        name = model.name or ""

        if "gemini" in name.lower():
            print(name)

except Exception as error:
    print("Could not retrieve models.")
    print(type(error).__name__, repr(error))

