# tools/registry.py

from tools.calculator import calculate
from tools.web_fetcher import fetch


# =====================================================
# TOOLS DEFINITIONS (Mistral function calling)
# =====================================================

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Effectue un calcul mathématique simple ou complexe (addition, soustraction, multiplication, division)",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string"
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fetch_web",
            "description": "Récupère le contenu texte nettoyé d'une page web à partir d'une URL",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string"
                    }
                },
                "required": ["url"]
            }
        }
    }
]


# =====================================================
# TOOL ROUTER
# =====================================================

def execute_tool(name: str, args: dict):

    name = name.lower().strip()

    if name == "calculator":
        return calculate(args.get("expression", ""))

    if name == "fetch_web":
        return fetch(args.get("url", ""))

    return f"❌ Tool inconnu : {name}"