class BaseAgent:
    name = "Base Agent"
    role = "Generic analysis"

    def analyze(self, context: dict) -> dict:
        raise NotImplementedError
