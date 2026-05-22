# memory/embedder.py

from mistralai.client import Mistral
import os


def get_embeddings_client():
    return Mistral(api_key=os.getenv("API_KEY"))


def embed_text(client, text: str):
    """
    Transforme un texte en vecteur (embedding)
    """

    response = client.embeddings.create(
        model="mistral-embed",
        inputs=[text]
    )

    return response.data[0].embedding