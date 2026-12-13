
from google import genai
from google.genai import types

from app.core.config import GEMINI_API_KEY
from app.prompts.health_assistant import HEALTH_ASSISTANT_INSTRUCTIONS

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(message: str, history: list = None) -> str:

    contents = []

    # Add previous conversation messages
    if history:
        for item in history:
            contents.append(
                types.Content(
                    role=item["role"],
                    parts=[
                        types.Part.from_text(text=item["content"])
                    ]
                )
            )

    # Add the current user message
    contents.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=message)
            ]
        )
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=HEALTH_ASSISTANT_INSTRUCTIONS,
            temperature=0.4
        )
    )

    return response.text
