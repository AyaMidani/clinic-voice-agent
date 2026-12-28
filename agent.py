from datetime import date, timedelta
from ollama import chat
from tools import check_free_times
from prompt import SYSTEM

MODEL = "qwen3.5:9b"


messages = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": "مرحبا، في موعد فاضي بكرا؟"},
]
print(SYSTEM)
# أول call: Gemma بيطلب الـ tool
response = chat(
    model=MODEL,
    messages=messages,
    tools=[check_free_times],
    think=False,
)
print("Text:", response.message.content)
print("Tool calls:", response.message.tool_calls)

# 1. نحفظ طلب Gemma بالمحادثة
messages.append(response.message)

# 2. ننفّذ كل tool طلبها
for call in response.message.tool_calls or []:
    result = check_free_times(**call.function.arguments)
    print("Tool result:", result)

    # 3. نحط النتيجة بالمحادثة
    messages.append(
        {
            "role": "tool",
            "tool_name": call.function.name,
            "content": str(result),
        }
    )

# 4. تاني call: Gemma بيجاوب، وهلأ معه المواعيد
final = chat(
    model=MODEL,
    messages=messages,
    tools=[check_free_times],
    think=False,
)
print("Answer:", final.message.content)

print("Call 1:", response.total_duration / 1e9, "s")
print("Call 2:", final.total_duration / 1e9, "s")
print("Stopped because:", final.done_reason)
