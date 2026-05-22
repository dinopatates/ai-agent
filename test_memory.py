import os
from dotenv import load_dotenv

load_dotenv()

from services.mistral_client import get_client
from agent.agent import build_messages
from agent.loop import run_agent

def test_memory():
    # Load system prompt
    def load_system_prompt() -> str:
        try:
            path = os.path.join("prompts", "system_prompt.txt")
            with open(path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except Exception as e:
            print(f"Error loading system prompt: {e}")
            return "Tu es un agent utile avec des outils."

    system_prompt = load_system_prompt()
    
    # First interaction
    print("=== FIRST INTERACTION ===")
    user_input1 = "Remember that my name is Albert."
    messages1 = build_messages(system_prompt, user_input1)
    client = get_client()
    response1 = run_agent(client, messages1)
    print(f"User: {user_input1}")
    print(f"Agent: {response1}")
    print()
    
    # Second interaction
    print("=== SECOND INTERACTION ===")
    user_input2 = "What is my name?"
    messages2 = build_messages(system_prompt, user_input2)
    response2 = run_agent(client, messages2)
    print(f"User: {user_input2}")
    print(f"Agent: {response2}")
    print()

if __name__ == "__main__":
    test_memory()