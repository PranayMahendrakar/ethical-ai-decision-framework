from .base import LlamaClient, console
from rich.panel import Panel

class AccountabilityMapper:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are an accountability and governance expert for AI systems."""
    
    def map(self, decision: str, org_context: str = "") -> str:
        console.print(Panel("📋 Mapping Accountability", style="blue"))
        prompt = f"""Map accountability for this AI decision:

Decision: {decision}
Organization Context: {org_context}

Define:
1. Decision makers and their responsibilities
2. Data providers and their obligations
3. Model developers accountability
4. Deployers and operators duties
5. Oversight mechanisms
6. Escalation procedures
7. Audit trails
8. Remediation responsibilities"""
        return self.client.generate(prompt, self.system)
