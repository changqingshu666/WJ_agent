import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("ZHIPU_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/",
)
stream = client.chat.completions.create(
    model="glm-5.3",
    messages=[
        {"role": "system", "content": "你是一个简洁的助手。"},
        {"role": "user", "content": "数到5，每个数字换行"},
    ],
    stream=True,
)

collected = ""
for chunk in stream:
    delta = chunk.choices[0].delta

    reasoning = getattr(
        delta,
        "reasoning_content",
        None,
    )
    if reasoning:
        print(
            f"[思考]{reasoning}",
            end="",
            flush=True,
        )

    if delta.content:
        collected += delta.content
        print(delta.content, end="", flush=True)

print("\n---完整拼接结果---")
print(collected)
