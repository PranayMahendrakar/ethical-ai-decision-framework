from .base import LlamaClient, console
from rich.panel import Panel

class RecommendationEngine:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are an AI ethics recommendation expert."""
    
    def recommend(self, analyses: dict) -> str:
        console.print(Panel("💡 Generating Recommendations", style="yellow"))
        summary = "\n".join([f"{k}: {v[:500]}..." for k, v in analyses.items()])
        prompt = f"""Based on these ethical analyses, provide comprehensive recommendations:

Analyses Summary:
{summary}

Provide:
1. Priority actions (immediate)
2. Short-term improvements
3. Long-term changes
4. Governance recommendations
5. Technical modifications
6. Process improvements
7. Monitoring requirements"""
        return self.client.generate(prompt, self.system)
