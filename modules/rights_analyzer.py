from .base import LlamaClient, console
from rich.panel import Panel

class RightsAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are a human rights and digital rights expert."""
    
    def analyze(self, decision: str) -> str:
        console.print(Panel("🛡️ Analyzing Rights Implications", style="green"))
        prompt = f"""Analyze rights implications of this AI decision:

Decision: {decision}

Consider:
1. Right to privacy
2. Right to non-discrimination
3. Right to due process
4. Right to explanation
5. Right to human oversight
6. Right to contest decisions
7. Data protection rights
8. Freedom of expression impacts

Provide rights impact assessment and safeguards needed."""
        return self.client.generate(prompt, self.system)
