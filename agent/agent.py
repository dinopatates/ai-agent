# agent/agent.py

from typing import List, Dict, Optional


def build_messages(system_prompt: str, user_prompt: str) -> List[Dict]:
    """
    Construit la liste des messages pour le modèle.

    Args:
        system_prompt (str): instructions globales de l'agent
        user_prompt (str): demande utilisateur

    Returns:
        List[Dict]: messages format OpenAI/Mistral
    """

    return [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]


# =========================================================
# OPTIONNEL (mais recommandé)
# =========================================================

def add_assistant_message(messages: List[Dict], content: str) -> None:
    """
    Ajoute une réponse assistant à l'historique
    """
    messages.append({
        "role": "assistant",
        "content": content
    })


def add_tool_message(messages: List[Dict], name: str, content: str, tool_call_id: str) -> None:
    """
    Ajoute une réponse de tool dans la conversation
    """
    messages.append({
        "role": "tool",
        "name": name,
        "content": content,
        "tool_call_id": tool_call_id
    })


def add_user_message(messages: List[Dict], content: str) -> None:
    """
    Permet d'ajouter dynamiquement un nouveau message utilisateur
    (utile si tu ajoutes mémoire conversationnelle plus tard)
    """
    messages.append({
        "role": "user",
        "content": content
    })