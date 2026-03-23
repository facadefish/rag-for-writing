from pydantic import BaseModel


class GenerateRequest(BaseModel):
    task_type: str
    prompt: str
    context: str = ""


class GenerateResponse(BaseModel):
    provider: str
    model: str
    content: str
    cached: bool
    quality_score: float
