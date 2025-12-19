from fastapi import FastAPI
from pydantic import BaseModel
from answer import generate_answer

app = FastAPI(title="GitaGPT API")

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

@app.post("/chat", response_model=AnswerResponse)
def chat(request: QuestionRequest):
    answer = generate_answer(request.question)
    return {"answer": answer}
