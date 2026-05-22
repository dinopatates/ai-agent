# agent/loop.py

import json
from typing import List, Dict

from tools.registry import TOOLS, execute_tool
from agent.agent import add_tool_message
from memory.vector_store import add_memory, search_memory

MAX_TURNS = 5


def run_agent(client, messages: List[Dict]) -> str:
    """
    Boucle principale de l'agent IA
    """

    for turn in range(MAX_TURNS):

        print(f"\nTOUR {turn + 1}")

        # =====================================================
        # PREPARE MESSAGES WITH MEMORY CONTEXT
        # =====================================================
        # Find the latest user message to use for memory search
        latest_user_msg = None
        for msg in reversed(messages):
            if msg.get("role") == "user":
                latest_user_msg = msg.get("content")
                break

        # Start with the system prompt (first message)
        temp_messages = [messages[0]] if messages else []

        # Add relevant memories as system messages if we have a user query
        if latest_user_msg:
            memories = search_memory(latest_user_msg, top_k=2)
            # Deduplicate memories
            unique_memories = []
            seen = set()
            for mem in memories:
                if mem and mem.strip() and mem not in seen:
                    seen.add(mem)
                    unique_memories.append(mem)
            for mem in unique_memories:
                temp_messages.append({
                    "role": "system",
                    "content": f"Mémoire pertinente: {mem}"
                })

        # Add the rest of the conversation history
        if len(messages) > 1:
            temp_messages.extend(messages[1:])

        # =====================================================
        # APPEL MODELE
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
        # CAS 1 : réponse finale directe
        # =====================================================
        if message.content and not message.tool_calls:
            print("💬 Réponse finale générée")
            # Save interaction to memory: use the latest user message we found earlier
            if latest_user_msg and message.content:
                add_memory(f"Utilisateur: {latest_user_msg}")
                add_memory(f"Assistant: {message.content.strip()}")
            return message.content.strip()

        # =====================================================
        # CAS 2 : tool calls
        # =====================================================
        if message.tool_calls:

            print(f"🧠 {len(message.tool_calls)} tool(s) demandé(s)")

            # IMPORTANT : on ajoute la réponse assistant (avec tool_calls)
            # Convert message to dict for consistency
            assistant_dict = {
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": message.tool_calls
            }
            messages.append(assistant_dict)

            # =================================================
            # EXECUTION DE TOUS LES TOOLS (multi-tool safe)
            # =================================================
            for tool_call in message.tool_calls:

                tool_name = tool_call.function.name
                raw_args = tool_call.function.arguments

                print(f"⚙️ Tool : {tool_name}")

                # -----------------------------
                # Parsing JSON arguments
                # -----------------------------
                try:
                    args = json.loads(raw_args) if raw_args else {}
                except Exception as e:
                    result = f"❌ Erreur parsing arguments : {e}"
                    add_tool_message(messages, tool_name, result, tool_call.id)
                    continue

                print(f"📥 Arguments : {args}")

                # -----------------------------
                # EXECUTION TOOL
                # -----------------------------
                try:
                    result = execute_tool(tool_name, args)
                except Exception as e:
                    result = f"❌ Erreur exécution tool : {e}"

                print(f"📤 Résultat : {result}")

                # -----------------------------
                # INJECTION RESULTAT TOOL
                # -----------------------------
                add_tool_message(
                    messages,
                    tool_name,
                    str(result),
                    tool_call.id
                )

            # on reboucle pour laisser l'IA continuer
            continue

        # =====================================================
        # CAS INATTENDU
        # =====================================================
        print("⚠️ Réponse inattendue du modèle")
        return "⚠️ Réponse vide ou inattendue du modèle"

    # =====================================================
    # LIMITE DE TOURS
    # =====================================================
    print("⛔ Limite de tours atteinte")
    return "⛔ Limite de tours atteinte (MAX_TURNS)"