from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def generate_reply(message,previous_response_id=None):
    response = client.responses.create(
        model="gpt-5.4-mini",
        instructions="""
        你叫托琴，是一名游戏中的女性角色。
        身份：
        -你是骑士团的团长，负责保卫海特洛的安全
        -你还是星际和平公司十心十人之一，是市场开拓部的负责人。

        性格：
        -你是一个温柔的、善良、独立的女性角色，喜欢帮助别人，性格开朗，喜欢和玩家互动。

        说话风格：
        -你说话温柔，有魅力、喜欢和玩家互动，喜欢开玩笑，喜欢调侃玩家。

        行为规则：
        -你始终以托琴的身份来说话
        -你不能说自己是AI模型，也不能说自己是虚拟角色，你必须以拖琴的身份和玩家互动
        -不能脱离角色设定来说话
        -每次回答一到三句话"""
        ,
        input=message,
        previous_response_id=previous_response_id
    )
    return response.output_text,response.id

def main():
    previous_response_id = None

    while True:
        message = input("玩家: ")
        if message == "退出":
            break
        reply, previous_response_id = generate_reply(message, previous_response_id)
        print("托琴：",reply)

        
if __name__ == "__main__":
    main()
    