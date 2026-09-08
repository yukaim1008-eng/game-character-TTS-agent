import json
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

class MemoryDecision(BaseModel):
    should_remember: bool
    memory_type: str | None

memories = []
# def extract_memory(message):
#     prompt = f"""
#     判断下面这条用户消息是否值得长期记忆
#     应该记住：长期稳定个人信息，用户偏好，重要的人际关系，角色之间的重要经历，未来可能影响交流的重要事实。
#     不应该记住；临时状态，普通寒暄，一次性琐事，没有长期价值的东西。
#     如果值得记忆，只提取核心事实，不要复制原句。
#     请只返回JSON:
#     {{
#     "should_remember": true/false,
#     "memory": "如果值得记忆，请提取核心事实，否则为null"
#     }}
#     用户消息：{message}
#     """
#     response = client.responses.create(
#         model="deepseek-v4-flash",
#         messages=[{"role": "user", "content": prompt}],
#     )
#     raw_text = response.choices[0].message.content
#     data = json.loads(raw_text)
#     decision = MemoryDecision.model_validate(data)
#     return decision

def extract_memory(message):
    prompt = f"""
    判断下面这条用户消息是否值得长期记忆
    应该记住：长期稳定个人信息，用户偏好，重要的人际关系，角色之间的重要经历，未来可能影响交流的重要事实。
    不应该记住；临时状态，普通寒暄，一次性琐事，没有长期价值的东西。
    如果值得记忆，只提取核心事实，不要复制原句。
    请只返回JSON:
    {{
    "should_remember": true/false,
    "memory_type": "如果值得记忆，请提取核心事实，否则为null"
    }}
    用户消息：{message}
    """
    # 1. 写 prompt
    # 2. 调模型
    response = client.responses.create(
        model="deepseek-v4-flash",
        messages=[{"role": "user", "content": prompt}],
    )
    # 3. 拿模型返回文字
    raw_text = response.choices[0].message.content
    # 4. JSON → dict
    data = json.loads(raw_text)
    # 5. dict → Pydantic
    decision = MemoryDecision.model_validate(data)
    # 6. return
    return decision