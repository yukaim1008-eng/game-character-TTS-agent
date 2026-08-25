from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def generate_reply(massage):
    response = client.responses.create(
        model="gpt-5.4-mini",
        input=massage
    )
    return response.output_text

def main():
    massage = input("玩家: ")
    reply = generate_reply(massage)
    print("角色",reply)

        
if __name__ == "__main__":
    main()
    