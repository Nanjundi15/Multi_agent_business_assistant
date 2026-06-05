"""
╔══════════════════════════════════════════════════════════════╗
║     MULTI-AGENT AI BUSINESS ASSISTANT                        ║
║     Built with: Python | LangChain | OpenAI | CrewAI-style   ║
║     Agents: Research | Marketing | Finance | Report          ║
╚══════════════════════════════════════════════════════════════╝

Author  : Your Name
GitHub  : github.com/yourprofile
LinkedIn: linkedin.com/in/yourprofile

Description:
    An autonomous multi-agent system where four specialized AI agents
    collaborate to deliver a full business intelligence report on any
    company or topic. Each agent has a defined role, tools, and
    memory — mimicking a real enterprise AI workflow.
"""

import os
import json
import time
from datetime import datetime
from agents.research_agent   import ResearchAgent
from agents.marketing_agent  import MarketingAgent
from agents.finance_agent    import FinanceAgent
from agents.report_agent     import ReportAgent
from utils.orchestrator      import Orchestrator
from utils.logger            import AgentLogger
from utils.dashboard         import launch_dashboard


def print_banner():
    banner = """
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║    🤖  MULTI-AGENT AI BUSINESS ASSISTANT  🤖                    ║
    ║                                                                  ║
    ║    [Research Agent]  →  [Marketing Agent]                        ║
    ║          ↓                      ↓                                ║
    ║    [Finance Agent]   →  [Report Agent]                           ║
    ║                                                                  ║
    ║    Powered by: Python · OpenAI · LangChain · AsyncIO             ║
    ╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    print_banner()
    logger = AgentLogger()

    # ── Configuration ──────────────────────────────────────────────────
    config = {
        "company"   : input("  Enter company / topic to analyze (e.g. Tesla): ").strip() or "Tesla",
        "industry"  : input("  Enter industry (e.g. Automotive): ").strip() or "Automotive",
        "run_id"    : datetime.now().strftime("%Y%m%d_%H%M%S"),
    }

    logger.info(f"Starting Multi-Agent pipeline for: {config['company']}")

    # ── Instantiate Agents ─────────────────────────────────────────────
    agents = {
        "research"  : ResearchAgent(config, logger),
        "marketing" : MarketingAgent(config, logger),
        "finance"   : FinanceAgent(config, logger),
        "report"    : ReportAgent(config, logger),
    }

    # ── Run Orchestrator ───────────────────────────────────────────────
    orchestrator = Orchestrator(agents, config, logger)
    results      = orchestrator.run_pipeline()

    # ── Save & Display ─────────────────────────────────────────────────
    output_path = f"reports/business_report_{config['run_id']}.json"
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)

    logger.success(f"Report saved → {output_path}")

    # ── Launch Visual Dashboard ────────────────────────────────────────
    print("\n  🌐  Launching visual dashboard …")
    launch_dashboard(results, config)


if __name__ == "__main__":
    main()
