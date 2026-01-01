from .base import LlamaClient, console
from rich.panel import Panel

class HarmAssessor:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are a harm assessment expert analyzing potential negative impacts of AI."""
    
    def assess(self, decision: str, context: str = "") -> str:
        console.print(Panel("⚠️ Assessing Potential Harms", style="red"))
        prompt = f"""Assess potential harms from this AI decision:

Decision: {decision}
Context: {context}

Analyze:
1. Physical harms
2. Psychological harms
3. Economic harms
4. Social harms
5. Privacy violations
6. Dignity impacts
7. Autonomy restrictions
8. Environmental impacts

For each harm:
- Likelihood (Low/Medium/High)
- Severity (Low/Medium/High)
- Affected populations
- Mitigation measures"""
        return self.client.generate(prompt, self.system)
