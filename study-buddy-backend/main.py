from fastapi import FastAPI
from pydantic import BaseModel
import openai

app = FastAPI(title="AI-Powered Study Buddy")

openai.api_key = "YOUR_API_KEY"

class TopicRequest(BaseModel):
    topic: str

@app.get("/")
def root():
    return {"message": "Backend is running successfully!"}

@app.post("/explain")
def explain_topic(request: TopicRequest):
    prompt = f"Explain: {request.topic}"
    # Here you can integrate OpenAI
    return {"explanation": "This is a placeholder explanation."}
