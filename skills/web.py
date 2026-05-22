from skills.base import Skill

class WebSkill(Skill):

    def __init__(self):
        super().__init__(
            name="web_analysis",
            description="Analyse du contenu web"
        )

    def can_handle(self, prompt: str) -> bool:
        return "http" in prompt

    def run(self, prompt: str, context: dict = None) -> str:
        content = context.get("content", "")
        return f"Analyse web rapide :\n{content[:500]}..."