# tools/web_fetcher.py

import requests
from bs4 import BeautifulSoup


def fetch(url: str) -> str:
    """
    Récupère et nettoie le contenu texte d'une page web
    """

    try:
        if not url:
            return "Erreur : URL vide"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # suppression des éléments inutiles
        for tag in soup(["script", "style", "meta", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n")

        clean_text = "\n".join(
            line.strip() for line in text.splitlines() if line.strip()
        )

        return clean_text if clean_text else "Page vide"

    except Exception as e:
        return f"Erreur fetch : {e}"