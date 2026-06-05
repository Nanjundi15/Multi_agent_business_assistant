"""
Finance Agent
─────────────
Role    : Deep-dive financial analysis — revenue trends, profitability,
          valuation multiples, risk metrics, and investment thesis.
LLM     : Groq (llama3-70b-8192) — FREE
Fallback: Rich simulated data when no API key is set
"""

import time
import random
from datetime import datetime
from utils.base_agent import BaseAgent


class FinanceAgent(BaseAgent):

    ROLE      = "Senior Financial Analyst & Investment Strategist"
    GOAL      = "Deliver rigorous financial analysis and actionable investment insights"
    BACKSTORY = (
        "You are a CFA charterholder with experience at Goldman Sachs and "
        "Bridgewater Associates. You specialise in quantitative modelling and "
        "identifying alpha-generating opportunities."
    )

    def __init__(self, config: dict, logger):
        super().__init__(config, logger, agent_name="FinanceAgent")

    def run(self, research_data: dict = None) -> dict:
        self.logger.agent_start(self.agent_name, self.ROLE)
        start   = time.time()
        company = self.config["company"]

        self._step("Parsing financial statements …")
        financials = self._get_financials(company)

        self._step("Computing profitability metrics …")
        profitability = self._get_profitability()

        self._step("Running comparable company analysis …")
        comps = self._get_comps(company)

        self._step("Modelling DCF valuation …")
        dcf = self._get_dcf(financials)

        self._step("Assessing risk matrix …")
        risk = self._get_risk()

        self._step("Formulating investment thesis …")
        thesis = self._get_thesis(company, financials, dcf)

        elapsed = round(time.time() - start, 2)
        self.logger.agent_done(self.agent_name, elapsed)

        return {
            "agent": self.agent_name, "role": self.ROLE,
            "elapsed_sec": elapsed, "timestamp": datetime.now().isoformat(),
            "financials": financials, "profitability": profitability,
            "comps": comps, "dcf": dcf, "risk": risk, "thesis": thesis,
        }

    def _get_financials(self, company):
        self._simulate_work(1.0)
        base   = random.randint(5, 80)
        growth = random.uniform(8, 35)
        series = []
        for i, yr in enumerate(["2021","2022","2023","2024","2025E"]):
            rev = round(base * ((1 + growth / 100) ** (i - 2)), 1)
            series.append({"year": yr, "revenue_bn": rev})
        return {
            "currency"       : "USD",
            "fiscal_year_end": "December",
            "revenue_series" : series,
            "latest_revenue" : f"${series[-2]['revenue_bn']}B",
            "revenue_growth" : f"{growth:.1f}% YoY",
            "gross_profit_bn": round(series[-2]["revenue_bn"] * random.uniform(0.35, 0.70), 1),
            "ebitda_bn"      : round(series[-2]["revenue_bn"] * random.uniform(0.15, 0.35), 1),
            "net_income_bn"  : round(series[-2]["revenue_bn"] * random.uniform(0.05, 0.20), 1),
            "free_cash_flow" : f"${random.randint(1,20)}B",
            "cash_on_hand"   : f"${random.randint(2,50)}B",
            "total_debt"     : f"${random.randint(1,30)}B",
            "shares_out"     : f"{random.randint(500,3000)}M",
        }

    def _get_profitability(self):
        self._simulate_work(0.5)
        return {
            "gross_margin"    : f"{random.uniform(30,70):.1f}%",
            "ebitda_margin"   : f"{random.uniform(15,35):.1f}%",
            "net_margin"      : f"{random.uniform(5,20):.1f}%",
            "roe"             : f"{random.uniform(12,40):.1f}%",
            "roa"             : f"{random.uniform(5,20):.1f}%",
            "roic"            : f"{random.uniform(8,30):.1f}%",
            "current_ratio"   : round(random.uniform(1.2, 3.5), 2),
            "debt_to_equity"  : round(random.uniform(0.1, 1.5), 2),
            "interest_coverage": round(random.uniform(5, 20), 1),
        }

    def _get_comps(self, company):
        self._simulate_work(0.6)
        return [
            {
                "company" : p,
                "ev_ebitda": round(random.uniform(12,35), 1),
                "pe_ratio" : round(random.uniform(15,55), 1),
                "ps_ratio" : round(random.uniform(2,12),  1),
                "ev_rev"   : round(random.uniform(3,10),  1),
            }
            for p in [company, "Peer A", "Peer B", "Peer C", "Industry Median"]
        ]

    def _get_dcf(self, fin):
        self._simulate_work(0.8)
        wacc        = round(random.uniform(7, 12), 1)
        terminal_gr = round(random.uniform(2, 4),  1)
        base_fcf    = random.randint(3, 25)
        intrinsic   = round(base_fcf * (1 + terminal_gr/100) / ((wacc - terminal_gr)/100), 1)
        current     = round(random.uniform(intrinsic*0.8, intrinsic*1.3), 2)
        upside      = round((intrinsic - current) / current * 100, 1)
        return {
            "wacc"           : f"{wacc}%",
            "terminal_growth": f"{terminal_gr}%",
            "intrinsic_value": f"${intrinsic}B enterprise value",
            "current_mktcap" : f"${round(current,1)}B",
            "upside_downside": f"{'+' if upside>0 else ''}{upside}%",
            "rating"         : "BUY" if upside>10 else ("HOLD" if upside>-10 else "SELL"),
            "price_target"   : f"${round(current*(1+upside/100),2)}",
        }

    def _get_risk(self):
        self._simulate_work(0.4)
        return [
            {"risk": "Market Risk",       "probability": "Medium", "impact": "High"},
            {"risk": "Regulatory Risk",   "probability": "Low",    "impact": "High"},
            {"risk": "Operational Risk",  "probability": "Medium", "impact": "Medium"},
            {"risk": "Liquidity Risk",    "probability": "Low",    "impact": "Low"},
            {"risk": "Geopolitical Risk", "probability": "Medium", "impact": "High"},
            {"risk": "Technology Risk",   "probability": "High",   "impact": "Medium"},
        ]

    def _get_thesis(self, company, fin, dcf):
        prompt = (
            f"Write a 2-sentence investment thesis for {company}. "
            f"Revenue growth: {fin['revenue_growth']}. DCF rating: {dcf['rating']}. "
            f"Upside: {dcf['upside_downside']}. Plain text only."
        )
        llm_text = self._llm_or_simulate(prompt, fallback=lambda: "__SIMULATED__")
        summary = llm_text if llm_text != "__SIMULATED__" else (
            f"{company} presents a compelling {dcf['rating'].lower()} opportunity underpinned "
            f"by strong top-line growth of {fin['revenue_growth']}, expanding margins, and "
            f"a robust free cash flow profile. DCF analysis suggests {dcf['upside_downside']} upside."
        )
        return {
            "rating"   : dcf["rating"],
            "summary"  : summary,
            "catalysts": [
                "New product launches in H2 FY2025",
                "International expansion into APAC markets",
                "Margin expansion from operational leverage",
                "Potential M&A accretion",
            ],
            "risks": [
                "Macro-economic headwinds compressing multiples",
                "Competitive disruption from well-funded entrants",
                "Execution risk on international strategy",
            ],
        }
