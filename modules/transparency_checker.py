from .base import LlamaClient, console
from rich.panel import Panel

class TransparencyChecker:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are a transparency and explainability expert for AI systems."""
    
    def check(self, decision: str, explanation: str = "") -> str:
        console.print(Panel("🔎 Checking Transparency", style="magenta"))
        prompt = f"""Evaluate the transparency of this AI decision:

Decision: {decision}
Provided Explanation: {explanation}

Assess:
1. Explainability - Can the decision be understood?
2. Interpretability - Are the factors clear?
3. Traceability - Can the process be followed?
4. Reproducibility - Can results be replicated?
5. Documentation quality
6. User-friendliness of explanations

Recommendations for improving transparency."""
        return self.client.generate(prompt, self.system)
