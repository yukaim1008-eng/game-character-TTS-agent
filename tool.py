import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


messages = [
    {"role": "user",
     "content": "托琴现在在哪里？哪里天气怎么样？"
    },
]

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

def get_weather(location):
    if location == "海特洛":
        return {
            "location": location,
            "temperature": 20,
            "description": "多云"
        }
    else:
        return {
            "error":"未知位置"
        }


tools = [
    {
        "type": "function",
        "function":{
            "name": "get_character_info",
            "description": "获取角色信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string", 
                        "description": "角色名称"
                        }
                },
                "required": ["name"],
                }
            }
        },

    {
        "type": "function",
        "function":{
            "name": "get_weather",
            "description": "获取天气信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string", 
                        "description": "位置名称"
                        }
                },
                "required": ["location"],
                }
            }
        },
]

tool_registry = {
    "get_character_info": get_character_info,
    "get_weather": get_weather
}



while True:

    response = client.chat.completions.create(
            model="deepseek-v4-flash",
            messages=messages,
            tools=tools,
            extra_body={
                "thinking": {
                    "type": "disabled"
                }
            }
        )

    assistant_message = response.choices[0].message
    messages.append(assistant_message)

    tool_calls = assistant_message.tool_calls
    if not tool_calls:
        print("助手:", assistant_message.content)
        break

    for tool_call in tool_calls:
        arguments = json.loads(tool_call.function.arguments)
        function = tool_registry.get(tool_call.function.name)
        if function is None:
            raise ValueError(f"未知工具： {tool_call.function.name} not found in tool registry.")

        result = function(**arguments)
        print("调用工具：", tool_call.function.name)
        print("参数：", arguments)
        print("结果：", result)

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False)
                }
            
        )
   
    


