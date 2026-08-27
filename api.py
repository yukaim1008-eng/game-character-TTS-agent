from fastapi import FastAPI
from pydantic import BaseModel

class Character(BaseModel):
    name: str
    role: str
    personality: str
class ChatRequest(BaseModel):
    message: str

app = FastAPI()

@app.post("/chat")
def chat(request: ChatRequest):
    return {"message": request.message}

@app.get("/character")
def get_character():
    return Character(
        name="托琴",
        role="骑士团团长",
        personality="温柔，善良,善解人意"
    )