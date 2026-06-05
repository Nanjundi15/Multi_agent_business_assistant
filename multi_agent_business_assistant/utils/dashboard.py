"""
Dashboard Generator
───────────────────
Generates a beautiful, animated HTML business intelligence dashboard
from multi-agent results and opens it in the default browser.
"""

import os
import json
import webbrowser
from datetime import datetime


def launch_dashboard(results: dict, config: dict):
    """Generate HTML dashboard and open in browser."""
    company  = config["company"]
    industry = config.get("industry", "N/A")
    html     = _build_html(results, company, industry)

    os.makedirs("reports", exist_ok=True)
    path = f"reports/{company.replace(' ', '_')}_dashboard.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

    abs_path = os.path.abspath(path)
    print(f"\n  📊  Dashboard saved → {abs_path}")
    print(f"  🌐  Opening in browser …\n")
    webbrowser.open(f"file://{abs_path}")
    return abs_path


def _build_html(results: dict, company: str, industry: str) -> str:
    """Build the full HTML dashboard string."""

    res  = results.get("research",  {})
    mkt  = results.get("marketing", {})
    fin  = results.get("finance",   {})
    rep  = results.get("report",    {})
    pipe = results.get("pipeline",  {})

    overview     = res.get("overview",    {})
    swot         = res.get("swot",        {})
    competitors  = res.get("competitors", [])
    news         = res.get("news",        [])
    trends       = res.get("trends",      [])
    sentiment    = mkt.get("sentiment",   {})
    digital      = mkt.get("digital",     {})
    personas     = mkt.get("personas",    [])
    benchmarks   = mkt.get("benchmarks",  {})
    strategy     = mkt.get("strategy",    [])
    financials   = fin.get("financials",  {})
    profitability= fin.get("profitability",{})
    dcf          = fin.get("dcf",         {})
    thesis       = fin.get("thesis",      {})
    risk         = fin.get("risk",        [])
    comps        = fin.get("comps",       [])
    recommendations = rep.get("recommendations", [])
    exec_summary = rep.get("executive_summary", "")

    revenue_series = financials.get("revenue_series", [])
    rev_labels     = json.dumps([r["year"]       for r in revenue_series])
    rev_data       = json.dumps([r["revenue_bn"] for r in revenue_series])

    sentiment_vals = [
        int(sentiment.get("positive", "65%").replace("%", "")),
        int(sentiment.get("neutral",  "20%").replace("%", "")),
        int(sentiment.get("negative", "15%").replace("%", "")),
    ]

    # Build competitor rows
    comp_rows = "".join([
        f"""<tr>
              <td>{c['name']}</td>
              <td>{c['market_share']}</td>
              <td><span class="badge badge-{c['threat_level'].lower()}">{c['threat_level']}</span></td>
              <td>{c['differentiator']}</td>
            </tr>"""
        for c in competitors
    ])

    # Build news rows
    news_rows = "".join([
        f"""<div class="news-item">
              <div class="news-meta">
                <span class="news-source">{n['source']}</span>
                <span class="news-date">{n['date']}</span>
                <span class="badge badge-positive">{n['sentiment']}</span>
              </div>
              <div class="news-headline">{n['headline']}</div>
            </div>"""
        for n in news
    ])

    # Build recommendations
    rec_cards = "".join([
        f"""<div class="rec-card priority-{r.get('priority','Medium').lower()}">
              <div class="rec-rank">#{r['rank']}</div>
              <div class="rec-domain">{r['domain']}</div>
              <div class="rec-action">{r['action']}</div>
              <div class="rec-impact">{r['impact']}</div>
              <div class="rec-priority">{r.get('priority','Medium')} Priority</div>
            </div>"""
        for r in recommendations[:6]
    ])

    # Build SWOT
    def swot_items(lst): return "".join([f"<li>{x}</li>" for x in lst])

    # Build risk matrix
    risk_rows = "".join([
        f"""<div class="risk-item">
              <div class="risk-name">{r['risk']}</div>
              <div class="risk-tags">
                <span class="badge badge-{r['probability'].lower()}">{r['probability']} Prob.</span>
                <span class="badge badge-{r['impact'].lower()}">{r['impact']} Impact</span>
              </div>
            </div>"""
        for r in risk
    ])

    # Social followers
    followers = digital.get("social_followers", {})
    social_html = "".join([
        f"<div class='social-item'><span class='social-platform'>{k}</span>"
        f"<span class='social-count'>{v}</span></div>"
        for k, v in followers.items()
    ])

    # Personas
    persona_cards = "".join([
        f"""<div class="persona-card">
              <div class="persona-name">{p['name']}</div>
              <div class="persona-meta">Age: {p['age_range']} | Income: {p['income']}</div>
              <div class="persona-pain">Pain points: {', '.join(p['pain_points'])}</div>
              <div class="persona-channel">Best channel: {p['preferred_ch'][0]}</div>
            </div>"""
        for p in personas
    ])

    # Pipeline stats
    total_time = pipe.get("total_elapsed", "N/A")
    agents_run = ", ".join([a.capitalize() for a in pipe.get("agents_run", [])])

    rating_color = {"BUY": "#00d4aa", "HOLD": "#f59e0b", "SELL": "#ef4444"}.get(
        thesis.get("rating", "HOLD"), "#f59e0b"
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{company} — Multi-Agent Business Intelligence Report</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@700;800&family=JetBrains+Mono:wght@400;500&display=swap');

  :root {{
    --bg-deep:   #060912;
    --bg-card:   #0d1117;
    --bg-card2:  #111827;
    --border:    rgba(255,255,255,0.07);
    --accent:    #00d4aa;
    --accent2:   #7c3aed;
    --accent3:   #f59e0b;
    --text:      #e2e8f0;
    --text-dim:  #94a3b8;
    --glow:      0 0 40px rgba(0,212,170,0.15);
    --card-r:    16px;
  }}

  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    background: var(--bg-deep);
    color: var(--text);
    font-family: 'Space Grotesk', sans-serif;
    overflow-x: hidden;
    min-height: 100vh;
  }}

  /* ── Animated background ── */
  body::before {{
    content: '';
    position: fixed; inset: 0; z-index: -1;
    background:
      radial-gradient(ellipse 80% 60% at 20% 10%,  rgba(124,58,237,0.12) 0%, transparent 60%),
      radial-gradient(ellipse 60% 50% at 80% 80%,  rgba(0,212,170,0.10)  0%, transparent 60%),
      radial-gradient(ellipse 100% 80% at 50% 50%, rgba(6,9,18,1)        0%, transparent 100%);
    animation: bgPulse 8s ease-in-out infinite alternate;
  }}
  @keyframes bgPulse {{
    from {{ opacity: 0.8; }}
    to   {{ opacity: 1.0; }}
  }}

  /* ── Header ── */
  header {{
    padding: 48px 60px 32px;
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    animation: slideDown 0.6s ease both;
  }}
  @keyframes slideDown {{ from {{ opacity:0; transform:translateY(-20px); }} to {{ opacity:1; transform:translateY(0); }} }}

  .header-left h1 {{
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem; font-weight: 800;
    background: linear-gradient(135deg, #fff 0%, var(--accent) 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    letter-spacing: -0.02em; line-height: 1;
  }}
  .header-left p {{ color: var(--text-dim); margin-top: 8px; font-size: 0.95rem; }}

  .header-badge {{
    background: linear-gradient(135deg, var(--accent2), var(--accent));
    padding: 10px 24px; border-radius: 50px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem; font-weight: 500; color: #fff;
    box-shadow: 0 0 30px rgba(0,212,170,0.3);
    animation: pulse 2s ease-in-out infinite;
  }}
  @keyframes pulse {{ 0%,100%{{ box-shadow: 0 0 30px rgba(0,212,170,0.3); }} 50%{{ box-shadow: 0 0 50px rgba(0,212,170,0.5); }} }}

  /* ── Pipeline bar ── */
  .pipeline {{
    display: flex; align-items: center; gap: 0;
    padding: 24px 60px;
    border-bottom: 1px solid var(--border);
    overflow-x: auto;
    animation: fadeIn 0.8s 0.2s ease both;
  }}
  @keyframes fadeIn {{ from {{ opacity:0; }} to {{ opacity:1; }} }}

  .pipe-node {{
    display: flex; flex-direction: column; align-items: center; gap: 6px;
    min-width: 140px;
  }}
  .pipe-icon {{
    width: 56px; height: 56px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.5rem;
    border: 1px solid var(--border);
    background: var(--bg-card2);
    position: relative; overflow: hidden;
    animation: popIn 0.5s ease both;
  }}
  .pipe-icon::after {{
    content: ''; position: absolute; inset: 0;
    background: linear-gradient(135deg, transparent 60%, rgba(255,255,255,0.05));
  }}
  .pipe-node:nth-child(1) .pipe-icon {{ border-color: #60a5fa; box-shadow: 0 0 20px rgba(96,165,250,0.2); }}
  .pipe-node:nth-child(3) .pipe-icon {{ border-color: #f472b6; box-shadow: 0 0 20px rgba(244,114,182,0.2); }}
  .pipe-node:nth-child(5) .pipe-icon {{ border-color: #34d399; box-shadow: 0 0 20px rgba(52,211,153,0.2); }}
  .pipe-node:nth-child(7) .pipe-icon {{ border-color: #fbbf24; box-shadow: 0 0 20px rgba(251,191,36,0.2); }}

  .pipe-label {{ font-size: 0.72rem; color: var(--text-dim); text-align: center; font-weight: 500; }}
  .pipe-status {{ font-size: 0.65rem; color: var(--accent); font-family: 'JetBrains Mono', monospace; }}

  .pipe-arrow {{ flex: 1; height: 2px; background: linear-gradient(90deg, var(--border), var(--accent), var(--border)); position: relative; min-width: 30px; }}
  .pipe-arrow::after {{
    content: '▶'; position: absolute; right: -8px; top: -9px;
    color: var(--accent); font-size: 0.7rem;
  }}

  @keyframes popIn {{ from {{ opacity:0; transform:scale(0.8); }} to {{ opacity:1; transform:scale(1); }} }}

  /* ── Grid layout ── */
  .container {{ padding: 40px 60px; }}

  .section-title {{
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--text-dim); margin-bottom: 20px;
    display: flex; align-items: center; gap: 10px;
  }}
  .section-title::after {{
    content: ''; flex: 1; height: 1px; background: var(--border);
  }}

  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }}
  .grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }}

  /* ── Cards ── */
  .card {{
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--card-r);
    padding: 28px;
    transition: transform 0.2s, box-shadow 0.2s;
    animation: cardIn 0.5s ease both;
  }}
  .card:hover {{ transform: translateY(-3px); box-shadow: var(--glow); }}
  @keyframes cardIn {{ from {{ opacity:0; transform:translateY(16px); }} to {{ opacity:1; transform:translateY(0); }} }}

  .card.span-2 {{ grid-column: span 2; }}
  .card.span-3 {{ grid-column: span 3; }}

  .card-title {{
    font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.1em;
    color: var(--text-dim); margin-bottom: 8px; font-weight: 600;
  }}
  .card-value {{
    font-family: 'Syne', sans-serif;
    font-size: 2rem; font-weight: 800; color: #fff;
    line-height: 1.1;
  }}
  .card-sub {{ font-size: 0.82rem; color: var(--text-dim); margin-top: 4px; }}

  .card-accent-teal  {{ border-color: rgba(0,212,170,0.3); }}
  .card-accent-purple{{ border-color: rgba(124,58,237,0.3); }}
  .card-accent-amber {{ border-color: rgba(245,158,11,0.3); }}
  .card-accent-blue  {{ border-color: rgba(96,165,250,0.3); }}

  /* ── Stat ring ── */
  .stat-ring {{
    width: 100px; height: 100px; margin: 0 auto 16px;
    position: relative; display: flex; align-items: center; justify-content: center;
  }}
  .stat-ring svg {{ position: absolute; inset: 0; transform: rotate(-90deg); }}
  .stat-ring-value {{ font-family:'Syne',sans-serif; font-size:1.4rem; font-weight:800; color:#fff; }}

  /* ── Table ── */
  table {{ width: 100%; border-collapse: collapse; font-size: 0.875rem; }}
  th {{
    text-align: left; padding: 10px 14px;
    font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--text-dim); border-bottom: 1px solid var(--border);
    font-weight: 600;
  }}
  td {{ padding: 12px 14px; border-bottom: 1px solid var(--border); color: var(--text); }}
  tr:last-child td {{ border-bottom: none; }}
  tr:hover td {{ background: rgba(255,255,255,0.02); }}

  /* ── Badges ── */
  .badge {{
    display: inline-block; padding: 3px 10px; border-radius: 50px;
    font-size: 0.7rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em;
  }}
  .badge-high,     .badge-positive {{ background: rgba(0,212,170,0.15); color: #00d4aa; border: 1px solid rgba(0,212,170,0.3); }}
  .badge-medium                    {{ background: rgba(245,158,11,0.15); color: #f59e0b; border: 1px solid rgba(245,158,11,0.3); }}
  .badge-low,      .badge-negative {{ background: rgba(239,68,68,0.15);  color: #ef4444; border: 1px solid rgba(239,68,68,0.3); }}
  .badge-neutral                   {{ background: rgba(148,163,184,0.15);color: #94a3b8; border: 1px solid rgba(148,163,184,0.3); }}

  /* ── SWOT ── */
  .swot-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  .swot-box {{ border-radius: 12px; padding: 20px; }}
  .swot-box.s {{ background: rgba(0,212,170,0.08);  border: 1px solid rgba(0,212,170,0.2); }}
  .swot-box.w {{ background: rgba(239,68,68,0.08);  border: 1px solid rgba(239,68,68,0.2); }}
  .swot-box.o {{ background: rgba(96,165,250,0.08); border: 1px solid rgba(96,165,250,0.2); }}
  .swot-box.t {{ background: rgba(245,158,11,0.08); border: 1px solid rgba(245,158,11,0.2); }}
  .swot-label {{ font-weight: 700; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 10px; }}
  .swot-box.s .swot-label {{ color: #00d4aa; }}
  .swot-box.w .swot-label {{ color: #ef4444; }}
  .swot-box.o .swot-label {{ color: #60a5fa; }}
  .swot-box.t .swot-label {{ color: #f59e0b; }}
  .swot-box ul {{ list-style: none; }}
  .swot-box ul li {{ padding: 4px 0; font-size: 0.85rem; color: var(--text-dim); }}
  .swot-box ul li::before {{ content: '→ '; opacity: 0.5; }}

  /* ── News ── */
  .news-item {{ padding: 16px 0; border-bottom: 1px solid var(--border); }}
  .news-item:last-child {{ border-bottom: none; }}
  .news-meta {{ display: flex; gap: 10px; align-items: center; margin-bottom: 6px; }}
  .news-source {{ font-size: 0.72rem; font-weight: 700; color: var(--accent); text-transform: uppercase; }}
  .news-date   {{ font-size: 0.72rem; color: var(--text-dim); }}
  .news-headline {{ font-size: 0.9rem; color: var(--text); line-height: 1.4; }}

  /* ── Persona cards ── */
  .persona-card {{
    background: var(--bg-card2); border: 1px solid var(--border);
    border-radius: 12px; padding: 20px;
  }}
  .persona-name {{ font-weight: 700; font-size: 1rem; margin-bottom: 8px; color: #fff; }}
  .persona-meta, .persona-pain, .persona-channel {{
    font-size: 0.8rem; color: var(--text-dim); margin-bottom: 4px;
  }}

  /* ── Recommendations ── */
  .rec-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }}
  .rec-card {{
    background: var(--bg-card2); border: 1px solid var(--border);
    border-radius: 12px; padding: 20px;
    position: relative; overflow: hidden;
    transition: transform 0.2s, border-color 0.2s;
  }}
  .rec-card:hover {{ transform: translateY(-2px); }}
  .rec-card.priority-high   {{ border-top: 3px solid var(--accent);  }}
  .rec-card.priority-medium {{ border-top: 3px solid var(--accent3); }}
  .rec-rank {{ font-family:'Syne',sans-serif; font-size:2.5rem; font-weight:800; color:rgba(255,255,255,0.06); position:absolute; top:10px; right:14px; }}
  .rec-domain {{ font-size:0.7rem; text-transform:uppercase; letter-spacing:0.1em; color:var(--accent); font-weight:700; margin-bottom:8px; }}
  .rec-action {{ font-size:0.88rem; font-weight:600; color:#fff; margin-bottom:8px; line-height:1.4; }}
  .rec-impact {{ font-size:0.78rem; color:var(--text-dim); margin-bottom:10px; }}
  .rec-priority {{ font-size:0.7rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; }}
  .priority-high   .rec-priority {{ color: var(--accent); }}
  .priority-medium .rec-priority {{ color: var(--accent3); }}

  /* ── Risk ── */
  .risk-item {{ display:flex; justify-content:space-between; align-items:center; padding:10px 0; border-bottom:1px solid var(--border); }}
  .risk-item:last-child {{ border-bottom:none; }}
  .risk-name {{ font-size:0.88rem; font-weight:500; }}
  .risk-tags {{ display:flex; gap:8px; }}

  /* ── Social ── */
  .social-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:12px; }}
  .social-item {{ display:flex; justify-content:space-between; align-items:center; padding:10px 14px; background:var(--bg-card2); border-radius:8px; border:1px solid var(--border); }}
  .social-platform {{ font-size:0.8rem; color:var(--text-dim); }}
  .social-count {{ font-size:0.85rem; font-weight:700; color:var(--accent); font-family:'JetBrains Mono',monospace; }}

  /* ── Investment rating badge ── */
  .rating-badge {{
    display: inline-block; padding: 8px 28px;
    border-radius: 8px; font-family:'Syne',sans-serif;
    font-size: 1.6rem; font-weight: 800;
    background: rgba(0,212,170,0.15);
    border: 2px solid {rating_color};
    color: {rating_color};
    margin-bottom: 12px;
  }}

  /* ── Exec summary ── */
  .exec-text {{
    font-size: 0.9rem; line-height: 1.8; color: var(--text-dim);
    white-space: pre-line;
  }}

  /* ── Metric bars ── */
  .metric-bar {{ margin-bottom: 14px; }}
  .metric-bar-label {{ display:flex; justify-content:space-between; font-size:0.8rem; margin-bottom:5px; }}
  .metric-bar-track {{ height:6px; background:var(--border); border-radius:3px; overflow:hidden; }}
  .metric-bar-fill {{ height:100%; border-radius:3px; transition:width 1s ease; }}

  /* ── Footer ── */
  footer {{
    margin-top: 60px; padding: 32px 60px;
    border-top: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center;
    color: var(--text-dim); font-size: 0.78rem;
  }}
  .footer-logo {{
    font-family:'Syne',sans-serif; font-weight:800; font-size:1rem;
    background:linear-gradient(135deg, #fff, var(--accent));
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
  }}

  /* ── Scrollbar ── */
  ::-webkit-scrollbar {{ width:6px; }}
  ::-webkit-scrollbar-track {{ background: var(--bg-deep); }}
  ::-webkit-scrollbar-thumb {{ background: var(--border); border-radius:3px; }}

  /* ── Section spacing ── */
  section {{ margin-bottom: 48px; }}
</style>
</head>
<body>

<!-- ══ HEADER ══════════════════════════════════════════════════════════ -->
<header>
  <div class="header-left">
    <h1>🤖 {company}</h1>
    <p>Multi-Agent Business Intelligence Report · {industry} · Generated {datetime.now().strftime("%B %d, %Y at %H:%M")}</p>
  </div>
  <div class="header-badge">⚡ 4 AI Agents · {total_time}s Pipeline</div>
</header>

<!-- ══ PIPELINE VISUALISATION ═══════════════════════════════════════════ -->
<div class="pipeline">
  <div class="pipe-node">
    <div class="pipe-icon">🔍</div>
    <div class="pipe-label">Research<br>Agent</div>
    <div class="pipe-status">✓ DONE</div>
  </div>
  <div class="pipe-arrow"></div>
  <div class="pipe-node">
    <div class="pipe-icon">📣</div>
    <div class="pipe-label">Marketing<br>Agent</div>
    <div class="pipe-status">✓ DONE</div>
  </div>
  <div class="pipe-arrow"></div>
  <div class="pipe-node">
    <div class="pipe-icon">💰</div>
    <div class="pipe-label">Finance<br>Agent</div>
    <div class="pipe-status">✓ DONE</div>
  </div>
  <div class="pipe-arrow"></div>
  <div class="pipe-node">
    <div class="pipe-icon">📋</div>
    <div class="pipe-label">Report<br>Agent</div>
    <div class="pipe-status">✓ DONE</div>
  </div>
</div>

<div class="container">

<!-- ══ KPI STRIP ════════════════════════════════════════════════════════ -->
<section>
  <div class="section-title">📊 Key Metrics</div>
  <div class="grid-4">
    <div class="card card-accent-teal" style="animation-delay:0.1s">
      <div class="card-title">Market Cap</div>
      <div class="card-value">{overview.get('market_cap','N/A')}</div>
      <div class="card-sub">{industry}</div>
    </div>
    <div class="card card-accent-blue" style="animation-delay:0.15s">
      <div class="card-title">Revenue TTM</div>
      <div class="card-value">{overview.get('revenue_ttm','N/A')}</div>
      <div class="card-sub">{financials.get('revenue_growth','N/A')}</div>
    </div>
    <div class="card card-accent-purple" style="animation-delay:0.2s">
      <div class="card-title">Brand Sentiment</div>
      <div class="card-value">{sentiment.get('overall_score','N/A')}<span style="font-size:1rem;color:var(--text-dim)">/10</span></div>
      <div class="card-sub">{sentiment.get('positive','N/A')} positive mentions</div>
    </div>
    <div class="card" style="animation-delay:0.25s; border-color:{rating_color}40">
      <div class="card-title">Investment Rating</div>
      <div class="card-value" style="color:{rating_color}">{thesis.get('rating','N/A')}</div>
      <div class="card-sub">DCF upside: {dcf.get('upside_downside','N/A')}</div>
    </div>
  </div>
</section>

<!-- ══ EXECUTIVE SUMMARY ════════════════════════════════════════════════ -->
<section>
  <div class="section-title">📝 Executive Summary</div>
  <div class="card span-3" style="animation-delay:0.3s">
    <div class="exec-text">{exec_summary}</div>
  </div>
</section>

<!-- ══ RESEARCH ════════════════════════════════════════════════════════ -->
<section>
  <div class="section-title">🔍 Research Intelligence</div>
  <div class="grid-2">

    <!-- Company Overview -->
    <div class="card" style="animation-delay:0.35s">
      <div class="card-title">Company Overview</div>
      <table>
        <tr><td style="color:var(--text-dim);width:120px">Founded</td><td>{overview.get('founded','N/A')}</td></tr>
        <tr><td style="color:var(--text-dim)">Employees</td><td>{overview.get('employees','N/A')}</td></tr>
        <tr><td style="color:var(--text-dim)">HQ</td><td>{overview.get('hq','N/A')}</td></tr>
        <tr><td style="color:var(--text-dim)">Free Cash Flow</td><td>{financials.get('free_cash_flow','N/A')}</td></tr>
        <tr><td style="color:var(--text-dim)">Cash on Hand</td><td>{financials.get('cash_on_hand','N/A')}</td></tr>
      </table>
    </div>

    <!-- SWOT -->
    <div class="card" style="animation-delay:0.4s">
      <div class="card-title">SWOT Analysis</div>
      <div class="swot-grid">
        <div class="swot-box s">
          <div class="swot-label">💪 Strengths</div>
          <ul>{swot_items(swot.get('strengths',[]))}</ul>
        </div>
        <div class="swot-box w">
          <div class="swot-label">⚠ Weaknesses</div>
          <ul>{swot_items(swot.get('weaknesses',[]))}</ul>
        </div>
        <div class="swot-box o">
          <div class="swot-label">🚀 Opportunities</div>
          <ul>{swot_items(swot.get('opportunities',[]))}</ul>
        </div>
        <div class="swot-box t">
          <div class="swot-label">🛡 Threats</div>
          <ul>{swot_items(swot.get('threats',[]))}</ul>
        </div>
      </div>
    </div>

    <!-- Competitors -->
    <div class="card" style="animation-delay:0.45s">
      <div class="card-title">Competitor Landscape</div>
      <table>
        <thead><tr><th>Company</th><th>Mkt Share</th><th>Threat</th><th>Edge</th></tr></thead>
        <tbody>{comp_rows}</tbody>
      </table>
    </div>

    <!-- News -->
    <div class="card" style="animation-delay:0.5s">
      <div class="card-title">Recent News & Press</div>
      {news_rows}
    </div>

  </div>
</section>

<!-- ══ FINANCE ═════════════════════════════════════════════════════════ -->
<section>
  <div class="section-title">💰 Financial Intelligence</div>
  <div class="grid-2">

    <!-- Revenue Chart -->
    <div class="card" style="animation-delay:0.55s">
      <div class="card-title">Revenue Trend ($B)</div>
      <canvas id="revenueChart" height="220"></canvas>
    </div>

    <!-- Profitability -->
    <div class="card" style="animation-delay:0.6s">
      <div class="card-title">Profitability Metrics</div>
      <div style="margin-top:10px">
        <div class="metric-bar">
          <div class="metric-bar-label"><span>Gross Margin</span><span>{profitability.get('gross_margin','N/A')}</span></div>
          <div class="metric-bar-track"><div class="metric-bar-fill" id="gm" style="width:0%; background:linear-gradient(90deg,#00d4aa,#7c3aed)"></div></div>
        </div>
        <div class="metric-bar">
          <div class="metric-bar-label"><span>EBITDA Margin</span><span>{profitability.get('ebitda_margin','N/A')}</span></div>
          <div class="metric-bar-track"><div class="metric-bar-fill" id="em" style="width:0%; background:linear-gradient(90deg,#60a5fa,#7c3aed)"></div></div>
        </div>
        <div class="metric-bar">
          <div class="metric-bar-label"><span>Net Margin</span><span>{profitability.get('net_margin','N/A')}</span></div>
          <div class="metric-bar-track"><div class="metric-bar-fill" id="nm" style="width:0%; background:linear-gradient(90deg,#f59e0b,#ef4444)"></div></div>
        </div>
        <div class="metric-bar">
          <div class="metric-bar-label"><span>ROIC</span><span>{profitability.get('roic','N/A')}</span></div>
          <div class="metric-bar-track"><div class="metric-bar-fill" id="roic" style="width:0%; background:linear-gradient(90deg,#34d399,#00d4aa)"></div></div>
        </div>
      </div>
      <div style="margin-top:20px; display:flex; gap:16px; flex-wrap:wrap">
        <div><div style="font-size:0.72rem;color:var(--text-dim)">Debt/Equity</div><div style="font-weight:700;color:#fff">{profitability.get('debt_to_equity','N/A')}x</div></div>
        <div><div style="font-size:0.72rem;color:var(--text-dim)">ROE</div><div style="font-weight:700;color:#fff">{profitability.get('roe','N/A')}</div></div>
        <div><div style="font-size:0.72rem;color:var(--text-dim)">Current Ratio</div><div style="font-weight:700;color:#fff">{profitability.get('current_ratio','N/A')}</div></div>
        <div><div style="font-size:0.72rem;color:var(--text-dim)">Int. Coverage</div><div style="font-weight:700;color:#fff">{profitability.get('interest_coverage','N/A')}x</div></div>
      </div>
    </div>

    <!-- DCF / Investment Thesis -->
    <div class="card card-accent-teal" style="animation-delay:0.65s">
      <div class="card-title">DCF Valuation & Investment Thesis</div>
      <div class="rating-badge">{thesis.get('rating','HOLD')}</div>
      <p style="font-size:0.88rem;color:var(--text-dim);margin-bottom:16px">{thesis.get('summary','')}</p>
      <div style="display:flex;gap:24px;flex-wrap:wrap;margin-bottom:16px">
        <div><div class="card-title">WACC</div><div style="font-weight:700;color:#fff">{dcf.get('wacc','N/A')}</div></div>
        <div><div class="card-title">Terminal Growth</div><div style="font-weight:700;color:#fff">{dcf.get('terminal_growth','N/A')}</div></div>
        <div><div class="card-title">Price Target</div><div style="font-weight:700;color:var(--accent)">{dcf.get('price_target','N/A')}</div></div>
        <div><div class="card-title">Upside</div><div style="font-weight:700;color:{rating_color}">{dcf.get('upside_downside','N/A')}</div></div>
      </div>
      <div class="card-title" style="margin-top:16px">Key Catalysts</div>
      {"".join([f'<div style="font-size:0.82rem;color:var(--text-dim);padding:3px 0">✦ {c}</div>' for c in thesis.get('catalysts',[])])}
    </div>

    <!-- Risk Matrix -->
    <div class="card" style="animation-delay:0.7s">
      <div class="card-title">Risk Matrix</div>
      {risk_rows}
    </div>

  </div>
</section>

<!-- ══ MARKETING ═══════════════════════════════════════════════════════ -->
<section>
  <div class="section-title">📣 Marketing Intelligence</div>
  <div class="grid-2">

    <!-- Sentiment donut -->
    <div class="card" style="animation-delay:0.75s">
      <div class="card-title">Social Sentiment Distribution</div>
      <div style="display:flex;gap:24px;align-items:center">
        <canvas id="sentimentChart" width="180" height="180" style="max-width:180px"></canvas>
        <div>
          <div style="margin-bottom:10px">
            <div style="font-size:0.78rem;color:var(--text-dim)">Positive</div>
            <div style="font-size:1.5rem;font-weight:700;color:#00d4aa">{sentiment.get('positive','N/A')}</div>
          </div>
          <div style="margin-bottom:10px">
            <div style="font-size:0.78rem;color:var(--text-dim)">Neutral</div>
            <div style="font-size:1.5rem;font-weight:700;color:#94a3b8">{sentiment.get('neutral','N/A')}</div>
          </div>
          <div>
            <div style="font-size:0.78rem;color:var(--text-dim)">Negative</div>
            <div style="font-size:1.5rem;font-weight:700;color:#ef4444">{sentiment.get('negative','N/A')}</div>
          </div>
        </div>
      </div>
      <div style="margin-top:16px">
        <div class="card-title">Social Followers</div>
        <div class="social-grid">{social_html}</div>
      </div>
    </div>

    <!-- Digital presence -->
    <div class="card" style="animation-delay:0.8s">
      <div class="card-title">Digital Presence</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:10px">
        <div style="background:var(--bg-card2);border-radius:10px;padding:16px;border:1px solid var(--border)">
          <div style="font-size:0.72rem;color:var(--text-dim)">Domain Authority</div>
          <div style="font-size:1.8rem;font-weight:800;color:#fff">{digital.get('domain_authority','N/A')}</div>
        </div>
        <div style="background:var(--bg-card2);border-radius:10px;padding:16px;border:1px solid var(--border)">
          <div style="font-size:0.72rem;color:var(--text-dim)">Monthly Traffic</div>
          <div style="font-size:1.4rem;font-weight:800;color:var(--accent)">{digital.get('monthly_web_traffic','N/A')}</div>
        </div>
        <div style="background:var(--bg-card2);border-radius:10px;padding:16px;border:1px solid var(--border)">
          <div style="font-size:0.72rem;color:var(--text-dim)">SEO Score</div>
          <div style="font-size:1.8rem;font-weight:800;color:#fff">{digital.get('seo_score','N/A')}</div>
        </div>
        <div style="background:var(--bg-card2);border-radius:10px;padding:16px;border:1px solid var(--border)">
          <div style="font-size:0.72rem;color:var(--text-dim)">Backlinks</div>
          <div style="font-size:1.4rem;font-weight:800;color:var(--accent2)">{digital.get('backlinks','N/A')}</div>
        </div>
      </div>
      <div style="margin-top:20px">
        <div class="card-title">Campaign Benchmarks</div>
        <table style="margin-top:8px">
          <tr><td style="color:var(--text-dim)">Email Open Rate</td><td style="color:#fff">{benchmarks.get('email_open_rate','N/A')}</td></tr>
          <tr><td style="color:var(--text-dim)">Click-Through Rate</td><td style="color:#fff">{benchmarks.get('ctr','N/A')}</td></tr>
          <tr><td style="color:var(--text-dim)">CAC</td><td style="color:#fff">{benchmarks.get('cac','N/A')}</td></tr>
          <tr><td style="color:var(--text-dim)">LTV:CAC</td><td style="color:var(--accent)">{benchmarks.get('ltv_cac_ratio','N/A')}</td></tr>
          <tr><td style="color:var(--text-dim)">Top Channel</td><td style="color:#fff">{benchmarks.get('top_performing_ch','N/A')}</td></tr>
        </table>
      </div>
    </div>

    <!-- Personas -->
    <div class="card span-2" style="animation-delay:0.85s">
      <div class="card-title">Audience Personas</div>
      <div class="grid-3" style="margin-top:10px">{persona_cards}</div>
    </div>

  </div>
</section>

<!-- ══ RECOMMENDATIONS ════════════════════════════════════════════════ -->
<section>
  <div class="section-title">🎯 Strategic Recommendations</div>
  <div class="rec-grid">{rec_cards}</div>
</section>

<!-- ══ FOOTER ═══════════════════════════════════════════════════════════ -->
</div>
<footer>
  <div class="footer-logo">🤖 Multi-Agent AI Business Assistant</div>
  <div>Generated by 4 AI agents · Pipeline: {total_time}s · {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</div>
  <div style="font-family:'JetBrains Mono',monospace">Python · LangChain · OpenAI</div>
</footer>

<script>
// ── Revenue Chart ──────────────────────────────────────────────────────
const revCtx = document.getElementById('revenueChart').getContext('2d');
new Chart(revCtx, {{
  type: 'bar',
  data: {{
    labels: {rev_labels},
    datasets: [{{
      label: 'Revenue ($B)',
      data: {rev_data},
      backgroundColor: (ctx) => {{
        const g = ctx.chart.ctx.createLinearGradient(0,0,0,300);
        g.addColorStop(0, 'rgba(0,212,170,0.8)');
        g.addColorStop(1, 'rgba(124,58,237,0.3)');
        return g;
      }},
      borderRadius: 6,
      borderSkipped: false,
    }}]
  }},
  options: {{
    responsive: true,
    plugins: {{ legend: {{ display:false }}, tooltip: {{ callbacks: {{ label: v => ` ${{v.raw}}B` }} }} }},
    scales: {{
      x: {{ grid: {{ color:'rgba(255,255,255,0.04)' }}, ticks: {{ color:'#94a3b8' }} }},
      y: {{ grid: {{ color:'rgba(255,255,255,0.04)' }}, ticks: {{ color:'#94a3b8', callback: v => `${{v}}B` }} }}
    }}
  }}
}});

// ── Sentiment Donut ────────────────────────────────────────────────────
const senCtx = document.getElementById('sentimentChart').getContext('2d');
new Chart(senCtx, {{
  type: 'doughnut',
  data: {{
    labels: ['Positive', 'Neutral', 'Negative'],
    datasets: [{{
      data: {json.dumps(sentiment_vals)},
      backgroundColor: ['rgba(0,212,170,0.8)','rgba(148,163,184,0.5)','rgba(239,68,68,0.7)'],
      borderColor: 'transparent',
      hoverOffset: 6,
    }}]
  }},
  options: {{
    cutout: '72%',
    plugins: {{ legend: {{ display:false }}, tooltip: {{ callbacks: {{ label: v => ` ${{v.raw}}%` }} }} }},
  }}
}});

// ── Metric bars (animated) ─────────────────────────────────────────────
setTimeout(() => {{
  const bars = [
    ['gm',   '{profitability.get('gross_margin','50%').replace('%','')}'],
    ['em',   '{profitability.get('ebitda_margin','25%').replace('%','')}'],
    ['nm',   '{profitability.get('net_margin','12%').replace('%','')}'],
    ['roic', '{profitability.get('roic','15%').replace('%','')}'],
  ];
  bars.forEach(([id, val]) => {{
    const el = document.getElementById(id);
    if (el) el.style.width = parseFloat(val) + '%';
  }});
}}, 600);

// ── Card stagger animation ─────────────────────────────────────────────
document.querySelectorAll('.card').forEach((card, i) => {{
  card.style.animationDelay = `${{0.05 * i}}s`;
}});
</script>
</body>
</html>"""
