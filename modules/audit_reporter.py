from .base import LlamaClient, console
from rich.panel import Panel
import json
from datetime import datetime

class AuditReporter:
    def __init__(self):
        self.client = LlamaClient()
    
    def generate_report(self, analyses: dict, decision: str) -> str:
        console.print(Panel("📊 Generating Audit Report", style="cyan"))
        
        report = f"""# Ethical AI Decision Audit Report

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}
**Decision Under Review:** {decision}

---

"""
        for section, content in analyses.items():
            report += f"## {section.replace('_', ' ').title()}\n\n{content}\n\n---\n\n"
        
        return report
    
    def export(self, report: str, filename: str = "ethical_audit.md"):
        with open(filename, "w") as f:
            f.write(report)
        console.print(f"[green]Report saved to {filename}[/green]")
