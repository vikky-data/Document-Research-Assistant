
import time

from app.config import settings
from google import genai

client = genai.Client(api_key=settings.GOGGLE_GEMINI_API_KEY)


def generate_answer(question, context):
    prompt = f"""
    You are a document research assistant.

    Answer questions using only the supplied document context.
    Do not use outside knowledge.
    If the context does not contain the answer, say so clearly.
    Include the source document and page number when relevant.

    Document context:
    {context}

    User question:
    {question}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            return response.text

        except Exception as error:
            if "503" in str(error) and attempt < 2:
                time.sleep(2)
                continue

            raise
