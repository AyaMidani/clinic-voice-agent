from ollama import chat
from prompt import SYSTEM, tomorrow
from tools import check_free_times

MODEL = "qwen3.5:9b"
QUESTIONS = [
    "مرحبا، في موعد فاضي بكرا؟",
    "بدي موعد بكرا عند دكتور الأسنان",
    "Merhaba, yarın boş randevu var mı?",
    "Yarın diş doktoruna gelmek istiyorum",
    "Hi, any free times tomorrow?",
    "I want to see the dentist tomorrow",
]

for temperature in [1]:
    passed = 0
    for question in QUESTIONS * 5:
        response = chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": question},
            ],
            tools=[check_free_times],
            think=False,
            options={"temperature": temperature},
        )
        calls = response.message.tool_calls or []
        ok = any(c.function.arguments.get("date") == str(tomorrow) for c in calls)
        passed += ok
        print("✅" if ok else "❌", question)
        if not ok:
            print("   ", response.message.content)
    print(f"temperature={temperature}: {passed}/{len(QUESTIONS) * 5}\n")
