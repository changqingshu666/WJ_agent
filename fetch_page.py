import requests

url = "https://www.baidu.com"

print(f"===正在请求:{url}===")
resp = requests.get(url, timeout=10)
resp.encoding = "utf-8"

print(f"状态码:{resp.status_code}")
print(f"内容长度:{len(resp.text)}个字符")


start = resp.text.find("<title>")
end = resp.text.find("</title>")
if start != -1 and end != -1:
    print(f"网页标题:{resp.text[start + 7:end]}")


with open("page.html", "w", encoding="utf-8") as f:
    f.write(resp.text)
print("网页源码已保存到 page.html\n")


api_url = "https://httpbin.org/get"

try:
    print(f"===正在请求:{api_url}===")
    resp2 = requests.get(api_url, timeout=10, headers={"User-Agent": "WJ-agent-week1"})
    data = resp2.json()

    print(f"你的公网IP:{data.get('origin','未知')}")
    print(f"服务器看到的UA:{data['headers'].get('User-Agent','未知')}")
except requests.exceptions.Timeout:
    print(f"请求超时:通常是网络原因,重跑一次试试")
except requests.exceptions.RequestException as e:
    print(f"请求失败:{e}")

print("\n第一周第三个脚本全部跑通!🎉")
