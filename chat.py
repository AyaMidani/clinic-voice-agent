from ollama import chat
from prompt import SYSTEM

messages = [{"role": "system", "content": SYSTEM}]

while True:
    text = input("Customer: ")
    messages.append({"role": "user", "content": text})
    response = chat(model="qwen3.5:9b", messages=messages, think=False)
    messages.append(response.message)
    print("Agent:", response.message.content)
