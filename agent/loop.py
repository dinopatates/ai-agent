# agent/loop.py

import json
from typing import List, Dict

from tools.registry import TOOLS, execute_tool
from agent.agent import add_tool_message, update_memory
from memory.vector_store import add_memory, search_memory

MAX_TURNS = 5


def run_agent(client, messages: List[Dict]) -> str:

    for turn in range(MAX_TURNS):

        print(f"\n🔁 TOUR {turn + 1}")

        # =====================================================
        # 🧠 1. RÉCUPÉRER HISTORIQUE USER
        # =====================================================
        user_messages = [
            msg["content"]
            for msg in messages
            if msg.get("role") == "user"
        ]

        latest_user_msg = user_messages[-1] if len(user_messages) >= 1 else None
        previous_user_msg = user_messages[-2] if len(user_messages) >= 2 else None

        # =====================================================
        # 🧠 2. CONSTRUIRE CONTEXTE
        # =====================================================
        temp_messages = []

        if messages:
            temp_messages.append(messages[0])  # system prompt

        # 🔥 contexte conversationnel explicite
        if previous_user_msg:
            temp_messages.append({
                "role": "system",
                "content": f"""
Informations de conversation :

- Dernier message utilisateur : {latest_user_msg}
- Message précédent : {previous_user_msg}

Utilise ces informations si la question concerne l'historique.
"""
            })

        # 🔥 mémoire vectorielle
        if latest_user_msg:
            memories = search_memory(latest_user_msg, top_k=3)

            if memories:
                memory_text = "\n".join(memories)

                temp_messages.append({
                    "role": "system",
                    "content": f"""
Mémoire pertinente :

{memory_text}

Utilise ces informations seulement si elles sont utiles.
"""
                })

        # historique normal
        temp_messages.extend(messages[1:])

        # =====================================================
        # 🤖 APPEL MODELE
        # =====================================================
        try:
            response = client.chat.complete(
                model="codestral-latest",
                messages=temp_messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.0
            )
        except Exception as e:
            return f"❌ Erreur API : {e}"

        message = response.choices[0].message

        # =====================================================
        # ✅ CAS 1 : réponse finale
        # =====================================================
        if message.content and not message.tool_calls:
            print("💬 Réponse finale générée")

            # mémoire vectorielle (safe)
            if latest_user_msg:
                add_memory(f"Utilisateur: {latest_user_msg}")
                add_memory(f"Assistant: {message.content.strip()}")

            # mémoire conversationnelle
            messages.append({
                "role": "assistant",
                "content": message.content.strip()
            })

            update_memory(messages)

            return message.content.strip()

        # =====================================================
        # 🔧 CAS 2 : TOOL CALLS
        # =====================================================
        if message.tool_calls:

            print(f"🧠 {len(message.tool_calls)} tool(s) demandé(s)")

            messages.append({
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": message.tool_calls
            })

            for tool_call in message.tool_calls:

                tool_name = tool_call.function.name
                raw_args = tool_call.function.arguments

                print(f"⚙️ Tool : {tool_name}")

                try:
                    args = json.loads(raw_args) if raw_args else {}
                except Exception as e:
                    result = f"❌ Erreur parsing args : {e}"
                    add_tool_message(messages, tool_name, result, tool_call.id)
                    continue

                print(f"📥 Args : {args}")

                try:
                    result = execute_tool(tool_name, args)
                except Exception as e:
                    result = f"❌ Erreur tool : {e}"

                print(f"📤 Result : {result}")

                add_tool_message(
                    messages,
                    tool_name,
                    str(result),
                    tool_call.id
                )

            continue

        # =====================================================
        # ⚠️ CAS INATTENDU
        # =====================================================
        return "⚠️ Réponse vide ou inattendue"

    # =====================================================
    # ⛔ LIMITE
    # =====================================================
    return "⛔ Limite de tours atteinte"