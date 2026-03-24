from pydantic import BaseModel
from app.core.config import DEFAULT_MODEL


class ChatRequest(BaseModel):
    message: str
    llm_model_name: str = DEFAULT_MODEL