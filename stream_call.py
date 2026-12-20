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
    delta1 = chunk.choices[0].delta

    think_piece = getattr(
        delta1,
        "reasoning_content",
        None,
    )
    if think_piece:
        print(
            f"[思考]{think_piece}",
            end="",
            flush=True,
        )

    if delta1.content:
        collected += delta1.content
        print(delta1.content, end="", flush=True)

print("\n---完整拼接结果---")
print(collected)
