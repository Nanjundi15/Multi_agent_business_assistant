"""
Report Agent
────────────
Role    : Synthesise all agent outputs into a cohesive executive report.
LLM     : Groq (llama3-70b-8192) — FREE (used for executive summary)
Fallback: Rich simulated data when no API key is set
"""

import os
import json
import time
from datetime import datetime
from utils.base_agent import BaseAgent


class ReportAgent(BaseAgent):

    ROLE      = "Executive Business Intelligence Report Specialist"
    GOAL      = "Synthesise multi-agent intelligence into actionable C-suite reports"
    BACKSTORY = (
        "You are a former management consultant who specialised in delivering "
        "board-level intelligence briefs at BCG. You distil complexity into clarity."
    )

    def __init__(self, config: dict, logger):
        super().__init__(config, logger, agent_name="ReportAgent")

    def run(self, all_data: dict) -> dict:
        self.logger.agent_start(self.agent_name, self.ROLE)
        start   = time.time()
        company = self.config["company"]

        self._step("Synthesising cross-agent insights …")
        insights = self._synthesise(all_data)

        self._step("Drafting executive summary via Groq LLM …")
        exec_summary = self._exec_summary(company, all_data)

        self._step("Ranking strategic recommendations …")
        recs = self._rank_recs(all_data)

        self._step("Generating HTML dashboard …")
        html_path = self._gen_html(company)

        elapsed = round(time.time() - start, 2)
        self.logger.agent_done(self.agent_name, elapsed)

        return {
            "agent": self.agent_name, "role": self.ROLE,
            "elapsed_sec": elapsed, "timestamp": datetime.now().isoformat(),
            "company": company,
            "executive_summary": exec_summary,
            "key_insights": insights,
            "recommendations": recs,
            "html_report": html_path,
            "status": "COMPLETE",
        }

    def _synthesise(self, data):
        self._simulate_work(0.6)
        res = data.get("research",  {})
        fin = data.get("finance",   {})
        mkt = data.get("marketing", {})
        return [
            {
                "category"  : "Market Position",
                "insight"   : (
                    f"Strong competitive moat with {len(res.get('competitors',[]))} key rivals mapped. "
                    f"Brand sentiment {mkt.get('sentiment',{}).get('overall_score','N/A')}/10."
                ),
                "confidence": "High",
            },
            {
                "category"  : "Financial Health",
                "insight"   : (
                    f"Revenue {res.get('overview',{}).get('revenue_ttm','N/A')} TTM. "
                    f"Investment rating: {fin.get('thesis',{}).get('rating','N/A')}. "
                    f"DCF upside: {fin.get('dcf',{}).get('upside_downside','N/A')}."
                ),
                "confidence": "Medium-High",
            },
            {
                "category"  : "Growth Catalysts",
                "insight"   : (
                    f"Primary growth drivers: international expansion, AI integration, "
                    f"and {len(res.get('trends',[]))} identified macro-trends."
                ),
                "confidence": "High",
            },
            {
                "category"  : "Marketing Efficiency",
                "insight"   : (
                    f"Top channel: {mkt.get('benchmarks',{}).get('top_performing_ch','N/A')}. "
                    f"LTV:CAC ratio {mkt.get('benchmarks',{}).get('ltv_cac_ratio','N/A')}."
                ),
                "confidence": "High",
            },
        ]

    def _exec_summary(self, company, data):
        fin = data.get("finance",   {})
        mkt = data.get("marketing", {})
        res = data.get("research",  {})
        prompt = (
            f"Write a 4-sentence executive summary for {company}. "
            f"Market cap: {res.get('overview',{}).get('market_cap','N/A')}. "
            f"Revenue growth: {res.get('overview',{}).get('revenue_ttm','N/A')} TTM. "
            f"Brand sentiment: {mkt.get('sentiment',{}).get('overall_score','N/A')}/10. "
            f"Investment rating: {fin.get('thesis',{}).get('rating','N/A')} with "
            f"{fin.get('dcf',{}).get('upside_downside','N/A')} DCF upside. "
            f"Professional tone, plain text, no markdown."
        )
        llm_text = self._llm_or_simulate(prompt, fallback=lambda: "__SIMULATED__")
        if llm_text != "__SIMULATED__":
            return f"[AI-Generated via Groq LLaMA-3]\n\n{llm_text}"
        rating    = fin.get("thesis",    {}).get("rating",           "N/A")
        rev       = res.get("overview",  {}).get("revenue_ttm",      "N/A")
        mktcap    = res.get("overview",  {}).get("market_cap",        "N/A")
        sentiment = mkt.get("sentiment", {}).get("overall_score",    "N/A")
        upside    = fin.get("dcf",       {}).get("upside_downside",  "N/A")
        return (
            f"EXECUTIVE SUMMARY — {company.upper()}\n\n"
            f"Revenue stands at {rev} TTM with a market cap of {mktcap}. "
            f"Our DCF model indicates {upside} upside, supporting a {rating} recommendation. "
            f"Brand sentiment scores {sentiment}/10 with predominantly positive media coverage. "
            f"Strategic priorities include AI integration, international expansion, and margin optimisation."
        )

    def _rank_recs(self, data):
        self._simulate_work(0.4)
        mkt_recs = data.get("marketing", {}).get("strategy", [])
        catalysts = data.get("finance",  {}).get("thesis",   {}).get("catalysts", [])
        combined  = []
        for i, r in enumerate(mkt_recs):
            combined.append({
                "rank"    : i + 1,
                "domain"  : "Marketing",
                "action"  : r.get("recommendation", ""),
                "impact"  : r.get("expected_impact", ""),
                "priority": r.get("priority", "Medium"),
            })
        for i, c in enumerate(catalysts[:2], len(combined) + 1):
            combined.append({
                "rank"    : i,
                "domain"  : "Finance",
                "action"  : c,
                "impact"  : "Revenue / valuation accretion",
                "priority": "High",
            })
        return sorted(combined, key=lambda x: (x["priority"] != "High", x["rank"]))

    def _gen_html(self, company):
        os.makedirs("reports", exist_ok=True)
        path = f"reports/{company.replace(' ','_')}_report.html"
        with open(path, "w") as f:
            f.write(f"<!-- Placeholder — full dashboard via dashboard.py -->\n")
        return path
