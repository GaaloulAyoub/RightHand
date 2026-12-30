import os 
import platform 
from datetime import datetime

from dotenv import load_dotenv
from openai import APIError , OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)

MODEL = "qwen/qwen3.8-27b"

def get_time():
    return datetime.now().strftime("%d/%m/%Y %H:%M")

def get_os():
    return platform.system()

TOOLS = [{
    "type": "function",
    "function":{
        "name": "get_time",
        "description": "Donne la date de l'heure locales du PC",
        "parameters": {"type": "object","properties": {}},
    },
},       {
    "type": "function",
    "function":{
        "name": "get_os",
        "description": "Donne le système d'exploitation du PC",
        "parameters": {"type": "object","properties": {}},
    },
}
]

FUNCTIONS = {"get_time": get_time , "get_os": get_os}


def ask(messages):
    for _ in range(5):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            extra_body={"reasoning_effort": "none"},
        )
        message = response.choices[0].message

        if not message.tool_calls:
            messages.append({"role": "assistant", "content": message.content})
            return message.content

        messages.append({
            "role": "assistant",
            "content": message.content or "",
            "tool_calls": [call.model_dump() for call in message.tool_calls],
        })

        for call in message.tool_calls:
            result = FUNCTIONS[call.function.name]()
            messages.append({
                "role": "tool",  
                "tool_call_id": call.id,
                "content": result,
            })
    return "Arrêt: trop d'appels d'outils."

def main():
    messages = [
        {"role": "system", "content": "You are RightHand , an concise assistant."}]
    while True :
        question = input("Me > ").strip()
        if question.lower() in ["exit", "quit"]:
            break
        messages.append({"role": "user", "content": question})
        try:
            print("RightHand > " ,ask(messages))
        except APIError as error:
            print("Erreur API:", error)

if __name__ == "__main__":
    main()
        