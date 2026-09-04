from fastapi import FastAPI
from pydantic import BaseModel
from main import generate_reply
from main import generate_audio
from fastapi.staticfiles import StaticFiles


class Character(BaseModel):
    name: str
    role: str
    personality: str

class ChatRequest(BaseModel):
    message: str
    session_id: str = None
    request_id: str = None

app = FastAPI()

app.mount("/audio", StaticFiles(directory="audio"), name="audio")

@app.post("/chat")
def chat(request: ChatRequest):
    # generate_reply 现在只返回 reply，历史由内部 sessions 管理
    reply = generate_reply(request.message, session_id=request.session_id)
    audio = generate_audio(reply, voice_id="21m00Tcm4TlvDq8ikWAM")
    filename = f"output_{request.request_id}.mp3" if request.request_id else "output.mp3"
    filepath = f"audio/{filename}"
    with open(filepath, "wb") as f:
        for chunk in audio:
            f.write(chunk)
    return {"托琴": reply, "audio_file": filename}

@app.get("/character")
def get_character():
    return Character(
        name="托琴",
        role="骑士团团长",
        personality="温柔，善良,善解人意"
    )
