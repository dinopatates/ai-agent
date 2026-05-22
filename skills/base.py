class Skill:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def can_handle(self, prompt: str) -> bool:
        return False

    def run(self, prompt: str, context: dict = None) -> str:
        raise NotImplementedError