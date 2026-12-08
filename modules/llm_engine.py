import json
import urllib.request

TEXT_MODEL = "qwen3.5:4b"
VISION_MODEL = "qwen3-vl:4b"
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

def ask_ai(prompt: str, mode: str = "General Chat") -> str:
    if mode == "Code & Script Helper":
        system_prompt = (
            "You are an expert enterprise software & automation engineer. "
            "Write clean, secure, well-commented code for on-premise industrial environments."
        )
    else:
        system_prompt = (
            "You are a Sovereign On-Premise Enterprise AI Assistant running 100% offline. "
            "Give clear, accurate, and concise answers."
        )

    payload = {
        "model": TEXT_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "think": False
    }

    try:
        req = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=600) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            return result["message"]["content"]
    except Exception as e:
        return f"AI Error: {str(e)}"

if __name__ == "__main__":
    print("Testing Offline AI...")
    reply = ask_ai("What is an air-gapped AI system? Explain in 2 simple lines.")
    print("\nAI Response:\n", reply)
