import os
import math
import requests

from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("GLM_API_KEY")

memories = [
    "玩家不喜欢吃香菜。",
    "玩家的妹妹叫小雨，并且非常喜欢猫。",
    "玩家曾经和托琴参加过海特洛保卫战。",
    "玩家最喜欢吃牛肉面。"
]

query = "晚上不知道吃什么"

def get_embedding(texts):
    url="https://open.bigmodel.cn/api/paas/v4/embeddings"
    headers = {
        "Authorization":f"Bearer {api_key}",
        "Content-type":"application/json"
    }

    body = {
        "model" : "embedding-3",
        "input" : texts,
        "dimensions":1024
    }

    response = requests.post(
        url,
        headers=headers,
        json=body,
        timeout=30,
    )

    data = response.json()

    response.raise_for_status()

    return[
        item["embedding"]
        for item in data["data"]
    ]

memory_vectors = get_embedding(memories)

query_vectors = get_embedding([query])[0]

def cosine_similarity(a,b):
    dot_product = sum(
        x*y
        for x,y in zip(a,b)
    )

    norm_a = math.sqrt(
        sum(x*x for x in a)
    )

    norm_b = math.sqrt(
        sum(y*y for y in b)
    )

    return dot_product / (norm_a*norm_b)

results = [
    (memory, cosine_similarity(query_vectors, mv))
    for memory, mv in zip(memories, memory_vectors)
]


results.sort(
    key=lambda item:item[1],
    reverse=True
)

topk =2
top_memories = results[:topk]
for memory,score in top_memories:
    print(score,memory)