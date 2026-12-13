
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.services.emergency_service import detect_emergency
from app.services.gemini_service import generate_response
import logging

logger = logging.getLogger(__name__)
app = FastAPI(
    title="HealthHive API",
    description="Backend API for HealthHive - Smart Health Tracking and Wellness Assistant",
    version="1.0.0"
)



from typing import Literal
from pydantic import BaseModel, Field


class ChatHistoryMessage(BaseModel):
    role: Literal["user", "model"]
    content: str = Field(..., max_length=2000)
class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )
    history: list[ChatHistoryMessage] = Field(default_factory=list)
@app.get("/")
def home():
    return {
        "message": "Welcome to HealthHive API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "HealthHive Backend"
    }

@app.post("/chat")
def chat(request: ChatRequest):

    try:
        # Check for potential emergencies first
        if detect_emergency(request.message):
            return {
                "reply": (
                    "Your message may describe a medical emergency. "
                    "Please seek emergency medical help immediately. "
                    "If you are in India, call 112. "
                    "Do not rely on this chatbot for emergency care."
                )
            }

        # Generate a response using Gemini
        history = [
    item.model_dump()
    for item in request.history[-20:]
]

        reply = generate_response(
    request.message,
    history
)

        return {
            "reply": reply
        }

    except Exception as e:
      logger.exception("Error while generating chatbot response")

    raise HTTPException(
        status_code=500,
        detail="Unable to generate response. Please try again."
    )
