from ollama import chat
from prompt import SYSTEM
from tools import book_appointment, cancel_appointment
from listen import listen
from speak import speak

messages = [{"role": "system", "content": SYSTEM}]
TOOLS = {
    "book_appointment": book_appointment,
    "cancel_appointment": cancel_appointment,
}


def ask_model():
    response = chat(
        model="qwen3.5:9b",
        messages=messages,
        tools=list(TOOLS.values()),
        think=False,
    )
    messages.append(response.message)
    return response.message


while True:
    input("Press Enter to talk")
    text, language = listen()
    print("Customer:", text)
    if not text:
        continue
    messages.append({"role": "user", "content": text})
    reply = ask_model()

    while reply.tool_calls:  # the model wants a tool
        for call in reply.tool_calls:
            tool = TOOLS.get(call.function.name)
            if tool:
                result = tool(**call.function.arguments)
                print("   [tool]", result)
                messages.append(
                    {
                        "role": "tool",
                        "tool_name": call.function.name,
                        "content": result,
                    }
                )
        reply = ask_model()  # now it knows the result

    print("Agent:", reply.content)
    speak(reply.content, language)
