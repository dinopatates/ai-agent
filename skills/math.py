from skills.base import Skill

class MathSkill(Skill):

    def __init__(self):
        super().__init__(
            name="math",
            description="Effectue des calculs simples"
        )

    def can_handle(self, prompt: str) -> bool:
        return any(op in prompt for op in ["+", "-", "*", "/"])

    def run(self, prompt: str, context: dict = None) -> str:
        try:
            allowed = "0123456789+-*/(). "
            expr = "".join(c for c in prompt if c in allowed)
            result = eval(expr, {"__builtins__": None}, {})
            return f"Résultat : {result}"
        except:
            return "Erreur de calcul"