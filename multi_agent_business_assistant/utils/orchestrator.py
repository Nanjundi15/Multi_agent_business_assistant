"""
Orchestrator
────────────
The brain of the multi-agent system. Manages agent sequencing,
inter-agent data passing, error handling, and pipeline telemetry.

Pipeline:
    [ResearchAgent] ──┐
                      ├─► [ReportAgent] ──► Final Report
    [MarketingAgent]──┤
    [FinanceAgent] ───┘
"""

import time
from datetime import datetime


class Orchestrator:
    """
    Coordinates the execution of all agents in the correct sequence,
    passing relevant outputs as context to downstream agents.

    Design Pattern: Sequential with shared context (mimics CrewAI / LangGraph)
    """

    def __init__(self, agents: dict, config: dict, logger):
        self.agents  = agents
        self.config  = config
        self.logger  = logger
        self.results = {}

    def run_pipeline(self) -> dict:
        """
        Execute the full multi-agent pipeline.

        Sequence:
          1. ResearchAgent   (no dependencies)
          2. MarketingAgent  (reads Research output)
          3. FinanceAgent    (reads Research output)
          4. ReportAgent     (reads all 3 agent outputs)
        """
        pipeline_start = time.time()

        self.logger.info("=" * 60)
        self.logger.info("  ORCHESTRATOR  →  Starting pipeline …")
        self.logger.info("=" * 60)

        # ── Stage 1: Research ──────────────────────────────────────────
        self.logger.pipeline_stage(1, "Research Intelligence Gathering")
        self.results["research"] = self._run_agent("research")

        # ── Stage 2: Marketing & Finance in logical sequence ───────────
        self.logger.pipeline_stage(2, "Marketing Intelligence Analysis")
        self.results["marketing"] = self._run_agent(
            "marketing", research_data=self.results["research"]
        )

        self.logger.pipeline_stage(3, "Financial Intelligence Analysis")
        self.results["finance"] = self._run_agent(
            "finance", research_data=self.results["research"]
        )

        # ── Stage 3: Report synthesis ──────────────────────────────────
        self.logger.pipeline_stage(4, "Report Synthesis & Generation")
        self.results["report"] = self._run_agent(
            "report", all_data=self.results
        )

        # ── Pipeline telemetry ─────────────────────────────────────────
        pipeline_elapsed = round(time.time() - pipeline_start, 2)
        self.results["pipeline"] = {
            "status"       : "SUCCESS",
            "total_elapsed": pipeline_elapsed,
            "agents_run"   : list(self.agents.keys()),
            "timestamp"    : datetime.now().isoformat(),
            "config"       : self.config,
        }

        self.logger.info("=" * 60)
        self.logger.success(f"  PIPELINE COMPLETE in {pipeline_elapsed}s")
        self.logger.info("=" * 60)

        return self.results

    def _run_agent(self, agent_key: str, **kwargs) -> dict:
        """Run a single agent with error handling."""
        agent = self.agents[agent_key]
        try:
            return agent.run(**kwargs)
        except Exception as e:
            self.logger.error(f"Agent '{agent_key}' failed: {e}")
            return {"agent": agent_key, "status": "FAILED", "error": str(e)}
