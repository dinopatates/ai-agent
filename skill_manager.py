from skills.summarize import SummarizeSkill
from skills.math import MathSkill
from skills.web import WebSkill

class SkillManager:

    def __init__(self):
        self.skills = [
            WebSkill(),
            SummarizeSkill(),
            MathSkill()
        ]

    def select_skill(self, prompt: str):
        for skill in self.skills:
            if skill.can_handle(prompt):
                return skill
        return None

    def run(self, prompt: str, context=None):
        skill = self.select_skill(prompt)

        if skill:
            print(f"🧠 Skill utilisé : {skill.name}")
            return skill.run(prompt, context)

        return "Aucune skill adaptée"