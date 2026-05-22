# agent/agent.py

import json
import os
from typing import List, Dict

MEMORY_FILE = "memory.json"


# =========================================================
# MEMORY
# =========================================================

def load_memory() -> List[Dict]:
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_memory(memory: List[Dict]):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2, ensure_ascii=False)


def update_memory(messages: List[Dict]):
    filtered = [
        m for m in messages
        if m["role"] in ["user", "assistant"]
    ]

    save_memory(filtered[-10:])  # limite mémoire


# =========================================================
# FORMAT MEMORY (IMPORTANT)
# =========================================================

def format_memory(memory: List[Dict]) -> str:
    text = ""

    for m in memory:
        role = m["role"]
        content = m["content"]

        text += f"{role.upper()} : {content}\n"

    return text


# =========================================================
# BUILD MESSAGES (FIX ICI 🔥)
# =========================================================

def build_messages(system_prompt: str, user_prompt: str) -> List[Dict]:

    memory = load_memory()

    messages = [
        {
            "role": "system",
            "content": system_prompt + "\n\nTu as accès à l'historique de conversation. Utilise-le si nécessaire."
        }
    ]

    # 🔥 injection mémoire COMPRÉHENSIBLE
    if memory:
        messages.append({
            "role": "system",
            "content": f"Historique de conversation :\n\n{format_memory(memory)}"
        })

    messages.append({
        "role": "user",
        "content": user_prompt
    })

    return messages


# =========================================================
# HELPERS
# =========================================================

def add_tool_message(messages: List[Dict], name: str, content: str, tool_call_id: str):
    messages.append({
        "role": "tool",
        "name": name,
        "content": content,
        "tool_call_id": tool_call_id
    })