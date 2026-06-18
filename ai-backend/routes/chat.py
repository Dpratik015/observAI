from fastapi import APIRouter, Request
from services.chat_service import chat

router = APIRouter()


@router.post("/chat")
async def chat_endpoint(request: Request):

    body = await request.json()

    question = body.get("question")

    answer = chat(question)

    return {
        "answer": answer
    }