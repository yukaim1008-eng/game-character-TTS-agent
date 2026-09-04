from pydantic import BaseModel
import json
import os
from main import client

class CharacterReply(BaseModel):
    reply: str
    emotion: str
    speed: float

result = CharacterReply.model_validate()

response = client.responses.create(
    model="deepseek-v4-flash",
    input="玩家说：你是不是担心我",
    text={
        "format":{
            "type": "json_schema",
            "name":"Character_reply",
            "strict": True,
            "schema":{
                "type": "object",
                "properties": {
                    "reply": {"type": "string"},
                    "emotion": {"type": "string"},
                    "speed": {"type": "number"}
                },
                "required": ["reply", "emotion", "speed"],
                "additionalProperties": False
            }
        }
    }
)
data = json.loads(response.output_text)
print(data)
print(data['reply'])
print(data['emotion'])
print(data['speed'])
print(type(result))
print(result.reply)
print(result.emotion)
print(result.speed)