import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

tool_call=None


def get_character_info(name):
    if name == "托琴":
        return {
            "name": "托琴",
            "role": "骑士团的团长",
            "location": "海特洛",
        }
    else:
        return {
            "error":"角色不存在"
        }

tools = [
    {
        "type": "function",
        "name": "get_character_info",
        "description": "获取角色信息",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "角色名称"}
            },
            "required": ["name"],
            "additionalProperties": False
        },
        "strict": True
    }
]
response = client.responses.create(
    model="deepseek-v4-flash",
    input="托琴",
    tools=tools,)

for item in response.output:
    if item.type == "function_call":
        tool_call = item
        break

arguments = json.loads(tool_call.arguments)
result = get_character_info(arguments["name"])

second_response = client.responses.create(
    model="deepseek-v4-flash",
    input=[
        {"type": "message", "role": "user", "content": "托琴"},
        tool_call,
        {
            "type": "function_call_output",
            "call_id": tool_call.call_id,
            "output": json.dumps(result, ensure_ascii=False)
        }
    ],
    tools=tools
)

print(result)
print(second_response.output_text)