from fastapi import FastAPI
from pydantic import BaseModel
from main import generate_reply
from main import sessions
from main import generate_audio


class Character(BaseModel):
    name: str
    role: str
    personality: str
class ChatRequest(BaseModel):
    message: str
    request_id: str = None

app = FastAPI()

@app.post("/chat")
def chat(request: ChatRequest):
    previous_response_id = sessions.get(request.session_id, None)
    reply, response_id = generate_reply(request.message,previous_response_id)
    sessions[request.session_id] = response_id
    audio = generate_audio(reply, voice_id="2IMhx7gVdh8MluSFveHk")
    filename = f"output_{request.request_id}.mp3" if request.request_id else "output.mp3"
    with open(filename, "wb") as f:
        for chunk in audio:
            f.write(chunk)
    return { "托琴": reply, "response_id": response_id,
             "audio_file": filename }

@app.get("/character")
def get_character():
    return Character(
        name="托琴",
        role="骑士团团长",
        personality="温柔，善良,善解人意"
    )