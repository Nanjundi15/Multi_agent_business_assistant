# 🤖 Multi-Agent AI Business Assistant

> **A production-ready, agentic AI system** where four specialised AI agents
> collaborate autonomously to deliver comprehensive business intelligence reports.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR                          │
│  Manages agent sequencing, context sharing, telemetry    │
└──────┬──────────────────┬──────────────────┬────────────┘
       │                  │                  │
  ┌────▼─────┐      ┌─────▼──────┐    ┌──────▼──────┐
  │ Research │      │ Marketing  │    │   Finance   │
  │  Agent   │      │   Agent    │    │   Agent     │
  └────┬─────┘      └─────┬──────┘    └──────┬──────┘
       └──────────────────┴──────────────────┘
                           │
                    ┌──────▼──────┐
                    │   Report    │
                    │   Agent     │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Animated   │
                    │  HTML       │
                    │  Dashboard  │
                    └─────────────┘
```

## 🤖 Agents

| Agent | Role | Responsibilities |
|-------|------|-----------------|
| **Research Agent** | Senior Market Research Analyst | Company overview, competitor mapping, news scraping, SWOT, trend analysis |
| **Marketing Agent** | Chief Marketing Intelligence Officer | Sentiment analysis, SEO scoring, persona mapping, campaign benchmarking |
| **Finance Agent** | Senior Financial Analyst | Revenue trends, DCF valuation, risk matrix, investment thesis |
| **Report Agent** | Executive BI Report Specialist | Cross-agent synthesis, executive summary, HTML dashboard generation |

## 🚀 Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/yourprofile/multi-agent-business-assistant
cd multi-agent-business-assistant
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Add your OPENAI_API_KEY to .env
```

### 3. Run
```bash
python main.py
```

### 4. View Dashboard
The system automatically opens an animated HTML business intelligence
dashboard in your default browser.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| AI / LLM | OpenAI GPT-4, LangChain |
| Agent Pattern | CrewAI-inspired role/goal/backstory design |
| Orchestration | Custom sequential pipeline with context sharing |
| Output | Animated HTML dashboard (Chart.js) + JSON |
| Language | Python 3.11+ |
| IDE | PyCharm (fully compatible) |

## 📁 Project Structure

```
multi_agent_business_assistant/
├── main.py                    # Entry point
├── requirements.txt
├── README.md
├── agents/
│   ├── __init__.py
│   ├── research_agent.py      # Market intelligence
│   ├── marketing_agent.py     # Marketing analysis
│   ├── finance_agent.py       # Financial modelling
│   └── report_agent.py        # Report synthesis
├── utils/
│   ├── __init__.py
│   ├── base_agent.py          # Abstract base class
│   ├── orchestrator.py        # Pipeline coordinator
│   ├── logger.py              # Rich colour logger
│   └── dashboard.py           # HTML report generator
└── reports/                   # Auto-generated output
    ├── *.json                 # Structured data
    ├── *.html                 # Visual dashboards
    └── *.log                  # Pipeline logs
```

## 🎯 Key Design Patterns

- **CrewAI-inspired agent design** — each agent has a `role`, `goal`, and `backstory`
- **Abstract Base Class** — all agents inherit from `BaseAgent` (OOP/SOLID principles)
- **Orchestrator Pattern** — sequential pipeline with context passing between agents
- **Separation of Concerns** — each agent owns exactly one domain
- **Structured Outputs** — all agents return typed dicts for downstream consumption

## 📊 Sample Output

Running on "Tesla / Automotive" produces:
- ✅ 5 research sections (overview, SWOT, competitors, news, trends)
- ✅ 5 marketing sections (sentiment, digital, personas, benchmarks, strategy)
- ✅ 6 finance sections (financials, profitability, comps, DCF, risk, thesis)
- ✅ 1 animated HTML dashboard with live charts
- ✅ 1 structured JSON export
- ✅ 1 pipeline execution log

---

## 👤 Author

**Your Name**
- 🔗 LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)
- 🐙 GitHub: [github.com/yourprofile](https://github.com/yourprofile)
- 📧 Email: your@email.com

---

*Built to demonstrate production-grade agentic AI engineering.*
