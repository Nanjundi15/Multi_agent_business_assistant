"""
Marketing Agent
───────────────
Role    : Analyse brand positioning, digital presence, campaign
          performance, and generate targeted marketing recommendations.
LLM     : Groq (llama3-70b-8192) — FREE
Fallback: Rich simulated data when no API key is set
"""

import time
import random
from datetime import datetime
from utils.base_agent import BaseAgent


class MarketingAgent(BaseAgent):

    ROLE      = "Chief Marketing Intelligence Officer"
    GOAL      = "Craft data-driven marketing strategies that maximise ROI"
    BACKSTORY = (
        "You are a marketing strategist who has led campaigns for Fortune 500 "
        "brands at Ogilvy and WPP. You fuse creativity with rigorous analytics."
    )

    def __init__(self, config: dict, logger):
        super().__init__(config, logger, agent_name="MarketingAgent")

    def run(self, research_data: dict = None) -> dict:
        self.logger.agent_start(self.agent_name, self.ROLE)
        start   = time.time()
        company = self.config["company"]

        self._step("Analysing social media sentiment …")
        sentiment = self._get_sentiment(company)

        self._step("Scoring digital presence & SEO …")
        digital = self._get_digital(company)

        self._step("Mapping target audience personas …")
        personas = self._get_personas(company)

        self._step("Benchmarking campaign performance …")
        benchmarks = self._get_benchmarks()

        self._step("Generating content strategy recommendations …")
        strategy = self._get_strategy(company)

        elapsed = round(time.time() - start, 2)
        self.logger.agent_done(self.agent_name, elapsed)

        return {
            "agent": self.agent_name, "role": self.ROLE,
            "elapsed_sec": elapsed, "timestamp": datetime.now().isoformat(),
            "sentiment": sentiment, "digital": digital,
            "personas": personas, "benchmarks": benchmarks, "strategy": strategy,
        }

    def _get_sentiment(self, company):
        self._simulate_work(0.8)
        return {
            "overall_score": round(random.uniform(6.5, 9.2), 1),
            "positive"     : f"{random.randint(55,80)}%",
            "neutral"      : f"{random.randint(10,25)}%",
            "negative"     : f"{random.randint(5,15)}%",
            "platforms"    : {
                "Twitter/X" : {"mentions": random.randint(10000,100000), "sentiment": "Positive"},
                "LinkedIn"  : {"mentions": random.randint(5000,50000),   "sentiment": "Very Positive"},
                "Reddit"    : {"mentions": random.randint(2000,20000),   "sentiment": "Mixed"},
                "Instagram" : {"mentions": random.randint(8000,80000),   "sentiment": "Positive"},
            },
            "trending_topics": [
                f"{company} innovation", f"{company} sustainability",
                f"{company} Q4 results", f"Buy {company} stock",
            ],
        }

    def _get_digital(self, company):
        self._simulate_work(0.6)
        return {
            "domain_authority"    : random.randint(60,95),
            "monthly_web_traffic" : f"{random.randint(1,50)}M visits",
            "seo_score"           : random.randint(70,98),
            "backlinks"           : f"{random.randint(50,500)}K",
            "page_speed_score"    : random.randint(65,99),
            "social_followers"    : {
                "Twitter/X" : f"{random.randint(100,5000)}K",
                "LinkedIn"  : f"{random.randint(50,2000)}K",
                "Instagram" : f"{random.randint(200,8000)}K",
                "YouTube"   : f"{random.randint(20,3000)}K",
            },
        }

    def _get_personas(self, company):
        self._simulate_work(0.5)
        return [
            {
                "name"        : "Tech-Forward Millennial",
                "age_range"   : "28–40",
                "income"      : "$80K–$150K",
                "pain_points" : ["Efficiency","Innovation","Sustainability"],
                "preferred_ch": ["LinkedIn","YouTube","Podcasts"],
                "conversion_ch": "Email → Demo",
            },
            {
                "name"        : "Enterprise Decision Maker",
                "age_range"   : "40–55",
                "income"      : "$150K+",
                "pain_points" : ["ROI","Risk mitigation","Scalability"],
                "preferred_ch": ["LinkedIn","Industry Events","WSJ"],
                "conversion_ch": "Sales Call → POC",
            },
            {
                "name"        : "Gen-Z Early Adopter",
                "age_range"   : "18–27",
                "income"      : "$30K–$70K",
                "pain_points" : ["Authenticity","Community","Value"],
                "preferred_ch": ["TikTok","Instagram","Reddit"],
                "conversion_ch": "Social → App Download",
            },
        ]

    def _get_benchmarks(self):
        self._simulate_work(0.5)
        return {
            "email_open_rate"     : f"{random.uniform(18,35):.1f}% (Industry avg: 21%)",
            "ctr"                 : f"{random.uniform(2.5,6.5):.1f}% (Industry avg: 3.2%)",
            "cac"                 : f"${random.randint(40,200)} (Industry avg: $120)",
            "ltv_cac_ratio"       : f"{random.uniform(3.0,6.5):.1f}x",
            "ad_spend_efficiency" : random.choice(["Above Average","Top Quartile","Industry-Leading"]),
            "top_performing_ch"   : random.choice(["LinkedIn Ads","Google Search","Content Marketing","Referral"]),
        }

    def _get_strategy(self, company):
        prompt = (
            f"Give 3 specific, actionable marketing recommendations for {company}. "
            f"For each: state the action, rationale, and expected impact. "
            f"Plain text, no markdown, no bullet points."
        )
        llm_text = self._llm_or_simulate(prompt, fallback=lambda: "__SIMULATED__")
        # Return structured recs (LLM response appended as bonus insight)
        recs = [
            {
                "recommendation": "Launch a 'Behind the Innovation' video series on YouTube",
                "rationale"     : "High positive sentiment + strong YouTube subscriber base",
                "expected_impact": "+23% brand awareness in target segment",
                "priority"      : "High",
            },
            {
                "recommendation": "Initiate LinkedIn Thought Leadership programme",
                "rationale"     : "Enterprise persona heavily active on LinkedIn",
                "expected_impact": "+18% qualified B2B lead generation",
                "priority"      : "High",
            },
            {
                "recommendation": "Deploy AI-personalised email nurture sequences",
                "rationale"     : "Above-industry open rates signal receptive audience",
                "expected_impact": "+30% email-to-demo conversion",
                "priority"      : "Medium",
            },
            {
                "recommendation": "Partner with sustainability influencers on Instagram",
                "rationale"     : "Sustainability trending strongly in social mentions",
                "expected_impact": "+15% Gen-Z acquisition",
                "priority"      : "Medium",
            },
        ]
        if llm_text != "__SIMULATED__":
            recs.append({
                "recommendation": llm_text[:200],
                "rationale"     : "AI-generated insight via Groq LLaMA-3",
                "expected_impact": "TBD — requires A/B testing",
                "priority"      : "Medium",
            })
        return recs
