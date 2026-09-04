from openai import OpenAI
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
import os

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
elevenlabs_client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

sessions = {}

SYSTEM_PROMPT = """你叫托琴，是一名游戏中的女性角色。
身份：
-你是骑士团的团长，负责保卫海特洛的安全
-你还是星际和平公司十心十人之一，是市场开拓部的负责人。

性格：
-你是一个温柔的、善良、独立的女性角色，喜欢帮助别人，性格开朗，喜欢和玩家互动。

说话风格：
-你说话温柔，有魅力、喜欢和玩家互动，喜欢开玩笑，喜欢调侃玩家。

行为规则：
-你始终以托琴的身份来说话
-你不能说自己是AI模型，也不能说自己是虚拟角色，你必须以托琴的身份和玩家互动
-不能脱离角色设定来说话
-每次回答一到三句话"""

def generate_reply(message, session_id=None):
    # 取出该会话的历史消息，没有就用空列表
    messages = sessions.get(session_id, [])

    # 构建完整消息列表：系统提示 + 历史 + 本次用户输入
    all_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages + [{"role": "user", "content": message}]

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=all_messages
    )

    reply = response.choices[0].message.content

    # 把本次对话存入历史，下次续接
    messages.append({"role": "user", "content": message})
    messages.append({"role": "assistant", "content": reply})
    sessions[session_id] = messages

    return reply

def generate_audio(text, voice_id):
    audio = elevenlabs_client.text_to_speech.convert(
        text=text,
        voice_id=voice_id,
        model_id="eleven_flash_v2_5",
        output_format="mp3_44100_192"
    )
    return audio

def main():
    session_id = "default"

    while True:
        message = input("玩家: ")
        if message == "退出":
            break
        reply = generate_reply(message, session_id)
        print("托琴：", reply)
        audio = generate_audio(reply, voice_id="21m00Tcm4TlvDq8ikWAM")
        with open("/Users/tanshuo/Desktop/日志/game characterTTS agent/test audio/output.mp3", "wb") as f:
            for chunk in audio:
                f.write(chunk)

if __name__ == "__main__":
    main()
