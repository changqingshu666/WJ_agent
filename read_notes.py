lines = [
    "第1周:写三个脚本跑通,推上Github",
    "第2周:注册API,让模型开口说话",
    "第3周:手挫第一个会调工具的agent",
]

with open("notes.txt", "w", encoding="utf-8") as f:  # "w"=写模式
    for line in lines:
        f.write(line + "\n")


with open("notes.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("=== 一次性读完 ===")
print(content)


print("=== 逐行读 ===")
with open("notes.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"第{i}行: {line.strip()}")
