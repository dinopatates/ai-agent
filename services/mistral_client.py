# services/mistral_client.py

import os
from mistralai.client import Mistral


def get_client():
    """
    Initialise et retourne le client Mistral IA.
    La clé API est chargée depuis les variables d'environnement.
    """

    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("❌ API_KEY manquante. Vérifie ton fichier .env")

    return Mistral(api_key=api_key)