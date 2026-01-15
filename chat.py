from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_service import strict_rag_answer

router = APIRouter(prefix="/chat", tags=["Chat"])

class QuestionRequest(BaseModel):
    question: str

@router.post("/")
def chat(req: QuestionRequest):
    answer = strict_rag_answer(req.question)
    return {"answer": answer}
