#!/usr/bin/env python3
"""
Ethical AI Decision Framework
Evaluates AI decisions against ethical principles.
Author: Pranay M
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from modules import (
    PrincipleEvaluator, StakeholderAnalyzer, BiasDetector,
    FairnessAssessor, TransparencyChecker, AccountabilityMapper,
    HarmAssessor, RightsAnalyzer, RecommendationEngine, AuditReporter
)

console = Console()

def show_menu():
    table = Table(title="⚖️ Ethical AI Decision Framework", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Tool", style="green")
    table.add_column("Description", style="white")
    
    tools = [
        ("1", "Principle Evaluator", "Evaluate against ethical principles"),
        ("2", "Stakeholder Analyzer", "Analyze stakeholder impacts"),
        ("3", "Bias Detector", "Detect potential biases"),
        ("4", "Fairness Assessor", "Assess decision fairness"),
        ("5", "Transparency Checker", "Check transparency/explainability"),
        ("6", "Accountability Mapper", "Map accountability chains"),
        ("7", "Harm Assessor", "Assess potential harms"),
        ("8", "Rights Analyzer", "Analyze rights implications"),
        ("9", "Recommendation Engine", "Get improvement recommendations"),
        ("10", "Audit Reporter", "Generate audit report"),
        ("11", "Full Ethical Audit", "Run complete audit"),
        ("0", "Exit", "Exit the program")
    ]
    
    for opt, tool, desc in tools:
        table.add_row(opt, tool, desc)
    
    console.print(table)

def get_decision_input() -> tuple:
    console.print("\n[yellow]Enter the AI decision to evaluate:[/yellow]")
    decision = Prompt.ask("Decision")
    context = Prompt.ask("Context (optional)", default="")
    return decision, context

def main():
    console.print(Panel.fit(
        "[bold blue]⚖️ Ethical AI Decision Framework[/bold blue]\n"
        "[dim]Powered by Llama - Evaluate AI decisions ethically[/dim]",
        border_style="blue"
    ))
    
    evaluator = PrincipleEvaluator()
    stakeholder = StakeholderAnalyzer()
    bias = BiasDetector()
    fairness = FairnessAssessor()
    transparency = TransparencyChecker()
    accountability = AccountabilityMapper()
    harm = HarmAssessor()
    rights = RightsAnalyzer()
    recommender = RecommendationEngine()
    reporter = AuditReporter()
    
    current_decision = None
    current_context = ""
    analyses = {}
    
    while True:
        show_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="1")
        
        if choice == "0":
            console.print("[yellow]Goodbye![/yellow]")
            break
        
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8", "11"]:
            if not current_decision or Confirm.ask("Enter new decision?", default=False):
                current_decision, current_context = get_decision_input()
        
        try:
            if choice == "1":
                analyses["principles"] = evaluator.evaluate(current_decision, current_context)
            elif choice == "2":
                analyses["stakeholders"] = stakeholder.analyze(current_decision, current_context)
            elif choice == "3":
                data_desc = Prompt.ask("Data/training description (optional)", default="")
                analyses["bias"] = bias.detect(current_decision, data_desc)
            elif choice == "4":
                groups = Prompt.ask("Groups to consider (comma-separated, optional)", default="")
                group_list = [g.strip() for g in groups.split(",")] if groups else None
                analyses["fairness"] = fairness.assess(current_decision, group_list)
            elif choice == "5":
                explanation = Prompt.ask("Existing explanation (optional)", default="")
                analyses["transparency"] = transparency.check(current_decision, explanation)
            elif choice == "6":
                org = Prompt.ask("Organization context (optional)", default="")
                analyses["accountability"] = accountability.map(current_decision, org)
            elif choice == "7":
                analyses["harm"] = harm.assess(current_decision, current_context)
            elif choice == "8":
                analyses["rights"] = rights.analyze(current_decision)
            elif choice == "9":
                if analyses:
                    recommender.recommend(analyses)
                else:
                    console.print("[red]Run some analyses first![/red]")
            elif choice == "10":
                if analyses and current_decision:
                    report = reporter.generate_report(analyses, current_decision)
                    reporter.export(report)
                else:
                    console.print("[red]Run analyses first![/red]")
            elif choice == "11":
                console.print(Panel("Running Full Ethical Audit", style="bold green"))
                analyses["principles"] = evaluator.evaluate(current_decision, current_context)
                analyses["stakeholders"] = stakeholder.analyze(current_decision, current_context)
                analyses["bias"] = bias.detect(current_decision)
                analyses["fairness"] = fairness.assess(current_decision)
                analyses["transparency"] = transparency.check(current_decision)
                analyses["harm"] = harm.assess(current_decision, current_context)
                analyses["rights"] = rights.analyze(current_decision)
                recommender.recommend(analyses)
                console.print(Panel("[green]Full audit complete![/green]"))
                
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
            console.print("[yellow]Make sure Ollama is running: ollama serve[/yellow]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
