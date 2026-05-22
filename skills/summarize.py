from skills.base import Skill

class SummarizeSkill(Skill):

    def __init__(self):
        super().__init__(
            name="summarize",
            description="Résume un texte ou contenu web"
        )

    def can_handle(self, prompt: str) -> bool:
        keywords = ["résume", "résumé", "summary"]
        return any(k in prompt.lower() for k in keywords)

    def run(self, prompt: str, context: dict = None) -> str:
        content = context.get("content", "")
        return f"Résumé du contenu :\n{content[:500]}..."