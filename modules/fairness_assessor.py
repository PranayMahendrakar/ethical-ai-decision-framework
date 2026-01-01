from .base import LlamaClient, console
from rich.panel import Panel

class FairnessAssessor:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are a fairness assessment expert for AI systems."""
    
    def assess(self, decision: str, groups: list = None) -> str:
        console.print(Panel("⚖️ Assessing Fairness", style="cyan"))
        groups_info = f"Groups to consider: {', '.join(groups)}" if groups else ""
        prompt = f"""Assess the fairness of this AI decision:

Decision: {decision}
{groups_info}

Evaluate using fairness metrics:
1. Demographic Parity - Equal positive outcomes across groups
2. Equal Opportunity - Equal true positive rates
3. Equalized Odds - Equal TPR and FPR
4. Individual Fairness - Similar treatment for similar individuals
5. Counterfactual Fairness - Same outcome if protected attribute changed

Provide fairness score and recommendations."""
        return self.client.generate(prompt, self.system)
