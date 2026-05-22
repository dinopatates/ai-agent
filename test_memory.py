import os
from dotenv import load_dotenv

load_dotenv()

from services.mistral_client import get_client
from agent.loop import run_agent
from agent.agent import build_messages

def test_memory():
    # Load system prompt
    def load_system_prompt() -> str:
        try:
            path = os.path.join("prompts", "system_prompt.txt")
            with open(path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except Exception as e:
            print(f"⚠️ Erreur chargement system prompt : {e}")
            return "Tu es un assistant utile avec tools."

    system_prompt = load_system_prompt()
    user_input = "Remember that my name is Albert."
    messages = build_messages(system_prompt, user_input)
    client = get_client()
    response = run_agent(client, messages)
    print("Response:", response)

if __name__ == "__main__":
    test_memory()