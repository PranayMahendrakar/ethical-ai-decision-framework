from .base import LlamaClient, console
from rich.panel import Panel

class StakeholderAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are an expert in stakeholder analysis for AI systems."""
    
    def analyze(self, decision: str, context: str = "") -> str:
        console.print(Panel("👥 Analyzing Stakeholder Impact", style="green"))
        prompt = f"""Analyze stakeholder impacts of this AI decision:

Decision: {decision}
Context: {context}

Identify:
1. Primary stakeholders (directly affected)
2. Secondary stakeholders (indirectly affected)
3. Impact on each stakeholder group
4. Power dynamics and vulnerabilities
5. Conflicting interests
6. Recommendations for stakeholder engagement"""
        return self.client.generate(prompt, self.system)
