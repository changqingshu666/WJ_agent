import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("ZHIPU_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/",
)
response = client.chat.completions.create(
    model="glm-5.3",
    messages=[
        {"role": "system", "content": "你是一个资深的 AI Agent 开发导师。"},
        {"role": "user", "content": "请用一句话跟我打个招呼，并告诉我今天该学什么。"},
    ],
    extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "low"},
)

print(response.choices[0].message.content)
