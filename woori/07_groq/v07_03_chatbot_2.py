from dotenv import load_dotenv
import os
from groq import Groq
from termcolor import colored
import pyfiglet

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# 대화 기록 — 앞 대화를 기억시키려고 계속 쌓음
messages = [{"role":'system', "content" : "너는 아주 친절한 AI 전문가야 대답은 짧게 답하고 항상 한국말로 답해줘. 그리고 모르는거는 모른다고 대답해줘야해, 어디서 이상한거 갖다가 붙이면 안돼."}]
print(colored(pyfiglet.figlet_format("WELCOME"), "blue"))

# 'exit' 입력 전까지 반복
while True:
    q = input("나: ")
    if q == "exit":
        break
    # 내 질문을 기록에 추가
    messages.append({"role": "user", "content": q})
    res = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.7,            # 높을수록 다양한 답이 나온다.
    )
    answer = res.choices[0].message.content
    print("AI:", answer)
    # AI 답도 기록에 추가 → 다음 질문 때 앞 대화를 앎
    messages.append({"role": "assistant", "content": answer})