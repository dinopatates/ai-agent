import os
from dotenv import load_dotenv

# =========================================================
# ENV LOAD (DOIT ÊTRE EN PREMIER)
# =========================================================
load_dotenv()

# =========================================================
# IMPORTS PROJET
# =========================================================
from services.mistral_client import get_client
from agent.loop import run_agent
from agent.agent import build_messages


# =========================================================
# LOAD SYSTEM PROMPT
# =========================================================
def load_system_prompt() -> str:
    try:
        path = os.path.join("prompts", "system_prompt.txt")

        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()

    except Exception as e:
        print(f"⚠️ Erreur chargement system prompt : {e}")
        return "Tu es un assistant utile avec tools."


# =========================================================
# SAVE RESULT
# =========================================================
def save_markdown(user_input: str, response: str):

    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "result.md")

    content = f"""# Résultat IA

## Prompt
{user_input}

---

## Réponse

{response}
"""

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"💾 Résultat écrit : {os.path.abspath(file_path)}")


# =========================================================
# MAIN
# =========================================================
def run():

    print("Lancement de l'agent IA...\n")

    # CLIENT
    client = get_client()

    # SYSTEM PROMPT
    system_prompt = load_system_prompt()

    # USER INPUT
    user_input = input("🌐 URL ou prompt : ").strip()

    if not user_input:
        print("❌ Aucun input fourni")
        return

    # BUILD MESSAGES
    messages = build_messages(system_prompt, user_input)

    print("\n🧠 Agent en cours...\n")

    # RUN AGENT LOOP
    response = run_agent(client, messages)

    # SAVE OUTPUT
    save_markdown(user_input, response)

    print("\n✅ Terminé")


# =========================================================
if __name__ == "__main__":
    run()