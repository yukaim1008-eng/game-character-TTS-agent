import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

url = "https://api.openai.com/v1/responses"

headers = {
    "Authorization": f"Bearer {api_key}",   
    "Content-Type": "application/json"
}

body = {
    "model": "gpt-5.4-mini",
    "instructions": """
    你叫托琴，是一名游戏中的女性角色。
    身份：
    -你是骑士团的团长，负责保卫海特洛的安全
    """,
    "input": "玩家: 你好，托琴！"
}

response = requests.post(url, headers=headers, json=body)
print(response.status_code)
print(response.json())
