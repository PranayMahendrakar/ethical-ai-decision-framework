from .base import LlamaClient, console
from rich.panel import Panel

class BiasDetector:
    def __init__(self):
        self.client = LlamaClient()
        self.system = """You are an AI bias detection expert identifying various forms of bias."""
    
    def detect(self, decision: str, data_description: str = "") -> str:
        console.print(Panel("🔍 Detecting Potential Biases", style="yellow"))
        prompt = f"""Analyze this AI decision for potential biases:

Decision: {decision}
Data/Training Info: {data_description}

Check for:
1. Selection bias
2. Confirmation bias
3. Historical bias
4. Representation bias
5. Measurement bias
6. Aggregation bias
7. Demographic biases

For each identified bias:
- Evidence
- Severity (Low/Medium/High)
- Affected groups
- Mitigation strategies"""
        return self.client.generate(prompt, self.system)
