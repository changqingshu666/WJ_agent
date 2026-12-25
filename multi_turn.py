import os
import sys
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

MODEL = "glm-5.3"
BASE_URL = "https://open.bigmodel.cn/api/paas/v4/"
API_KEY_ENV = "ZHIPU_API_KEY"


def build_client() -> OpenAI:
    load_dotenv()
    api_key = os.environ.get(API_KEY_ENV)
    if not api_key:
        raise RuntimeError(f"缺少环境变量{API_KEY_ENV},请检查.env")
    return OpenAI(api_key=api_key, base_url=BASE_URL, timeout=30)


def chat(client: OpenAI, chat_history: list[dict]) -> str:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=list(chat_history),
        stream=False,
    )
    if not resp.choices:
        raise RuntimeError("接口返回了空choices")
    reply = resp.choices[0].message
    content = reply.content or ""
    chat_history.append({"role": reply.role, "content": content})
    return content


def main() -> None:
    client = build_client()
    chat_history = [
        {"role": "system", "content": "你是一个简洁的助手，请记住我说过的信息。"},
        {"role": "user", "content": "我叫小王，正在学习AIAgent开发。"},
    ]

    try:
        print("AI第一轮", chat(client, chat_history))
        chat_history.append({"role": "user", "content": "我叫什么名字，我正在学什么？"})
        print("AI第二轮：", chat(client, chat_history))
    except OpenAIError as e:
        print(f"模型调用失败：{e}", file=sys.stderr)
        sys.exit(1)

    print("\n--- 当前对话历史 ---")
    for item in chat_history:
        print(item["role"], ":", item["content"])


if __name__ == "__main__":
    main()
