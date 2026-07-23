"""
MarketMind AI – Flask Backend
Serves all frontend pages and exposes a REST API layer with realistic dummy data.
No real AI or database is connected – all responses are static sample data suitable
for hackathon / demo use.  Drop in IBM watsonx.ai calls where marked TODO.
"""

from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.secret_key = "marketmind-demo-secret-2025"

# ─────────────────────────────────────────────────────────────────────────────
# Page routes
# ─────────────────────────────────────────────────────────────────────────────

@app.route("/")
def landing():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/trends")
def trends():
    return render_template("trends.html")

@app.route("/competitors")
def competitors():
    return render_template("competitors.html")

@app.route("/sentiment")
def sentiment():
    return render_template("sentiment.html")

@app.route("/news")
def news():
    return render_template("news.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.route("/reports")
def reports():
    return render_template("reports.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")


# ─────────────────────────────────────────────────────────────────────────────
# REST API – /api/*  (all return JSON, CORS-friendly for future SPA use)
# ─────────────────────────────────────────────────────────────────────────────

def _make_date_series(months=12):
    """Return list of month label strings going back `months` from today."""
    now = datetime.now()
    return [(now - timedelta(days=30 * (months - 1 - i))).strftime("%b %Y")
            for i in range(months)]


# ── Dashboard summary ────────────────────────────────────────────────────────
@app.route("/api/dashboard/summary")
def api_dashboard_summary():
    return jsonify({
        "competitors_tracked": 142,
        "market_growth":       18.4,
        "trending_industries": 27,
        "sentiment_score":     84,
        "reports_generated":   94,
        "markets_analyzed":    312,
    })


# ── Market growth chart data ─────────────────────────────────────────────────
@app.route("/api/market/growth")
def api_market_growth():
    labels = _make_date_series(12)
    return jsonify({
        "labels": labels,
        "datasets": [
            {
                "label": "AI & Machine Learning",
                "data":  [42, 48, 51, 55, 60, 65, 72, 78, 85, 91, 98, 108],
                "color": "#3b82f6",
            },
            {
                "label": "Electric Vehicles",
                "data":  [38, 41, 45, 50, 54, 58, 64, 69, 74, 80, 88, 95],
                "color": "#06b6d4",
            },
            {
                "label": "FinTech",
                "data":  [28, 31, 34, 36, 40, 43, 47, 52, 57, 61, 66, 71],
                "color": "#8b5cf6",
            },
        ],
    })


# ── Industry distribution pie ────────────────────────────────────────────────
@app.route("/api/market/industries")
def api_market_industries():
    return jsonify({
        "labels": [
            "AI & ML", "FinTech", "HealthTech", "Electric Vehicles",
            "CleanEnergy", "SaaS", "Cybersecurity", "Other",
        ],
        "data":   [22, 18, 15, 14, 11, 9, 7, 4],
        "colors": [
            "#3b82f6", "#8b5cf6", "#06b6d4", "#10b981",
            "#f59e0b", "#ef4444", "#6366f1", "#94a3b8",
        ],
    })


# ── Competitor list ──────────────────────────────────────────────────────────
@app.route("/api/competitors")
def api_competitors():
    return jsonify([
        {
            "id": 1, "name": "Tesla", "industry": "Electric Vehicles",
            "market_share": 18.2, "growth": 12.4, "hq": "Austin, TX",
            "revenue": "$96.8B", "employees": "127,855",
            "strengths":   ["Brand recognition", "Supercharger network", "Full self-driving tech"],
            "weaknesses":  ["High price point", "Service center availability", "Quality control"],
            "opportunities": ["Energy storage expansion", "Robotaxi market", "India entry"],
            "threats":     ["BYD pricing pressure", "Legacy OEM EV ramp", "Regulatory risks"],
            "sentiment": 78, "trend": "up",
        },
        {
            "id": 2, "name": "BYD", "industry": "Electric Vehicles",
            "market_share": 22.1, "growth": 34.6, "hq": "Shenzhen, China",
            "revenue": "$84.9B", "employees": "570,000",
            "strengths":   ["Vertical integration", "Competitive pricing", "Battery technology"],
            "weaknesses":  ["Brand awareness outside Asia", "Software experience", "Service network"],
            "opportunities": ["European expansion", "Budget EV segment", "Energy storage"],
            "threats":     ["Trade tariffs", "Tesla FSD advantage", "Currency fluctuation"],
            "sentiment": 82, "trend": "up",
        },
        {
            "id": 3, "name": "OpenAI", "industry": "AI & Machine Learning",
            "market_share": 31.5, "growth": 220.0, "hq": "San Francisco, CA",
            "revenue": "$3.7B", "employees": "1,700",
            "strengths":   ["GPT-4 technology", "Developer ecosystem", "Microsoft partnership"],
            "weaknesses":  ["High compute costs", "Competition intensity", "Regulatory scrutiny"],
            "opportunities": ["Enterprise AI adoption", "Healthcare AI", "Education"],
            "threats":     ["Google Gemini", "Meta Llama open-source", "Data privacy regulation"],
            "sentiment": 88, "trend": "up",
        },
        {
            "id": 4, "name": "Stripe", "industry": "FinTech",
            "market_share": 14.8, "growth": 28.3, "hq": "San Francisco, CA",
            "revenue": "$14.4B", "employees": "8,000",
            "strengths":   ["Developer-first API", "Global reach", "Product breadth"],
            "weaknesses":  ["Enterprise sales cycle", "Pricing vs incumbents", "Fraud complexity"],
            "opportunities": ["Stablecoin payments", "SMB banking", "Climate pledge finance"],
            "threats":     ["PayPal competition", "Adyen in enterprise", "Regulatory fragmentation"],
            "sentiment": 85, "trend": "stable",
        },
        {
            "id": 5, "name": "Moderna", "industry": "HealthTech",
            "market_share": 8.6, "growth": -4.2, "hq": "Cambridge, MA",
            "revenue": "$6.8B", "employees": "5,800",
            "strengths":   ["mRNA platform", "COVID vaccine track record", "Pipeline breadth"],
            "weaknesses":  ["Revenue concentration", "Manufacturing scale", "Profitability"],
            "opportunities": ["Cancer vaccines", "Flu mRNA", "Rare disease"],
            "threats":     ["Pfizer competition", "mRNA IP disputes", "Post-COVID demand decline"],
            "sentiment": 62, "trend": "down",
        },
        {
            "id": 6, "name": "Palantir", "industry": "AI & Machine Learning",
            "market_share": 4.2, "growth": 17.8, "hq": "Denver, CO",
            "revenue": "$2.2B", "employees": "3,500",
            "strengths":   ["AIP platform", "Government contracts", "Data integration"],
            "weaknesses":  ["Valuation premium", "Sales cycle length", "Public perception"],
            "opportunities": ["Commercial AI expansion", "NATO partners", "Healthcare data"],
            "threats":     ["Microsoft Azure AI", "AWS data services", "Budget constraints"],
            "sentiment": 71, "trend": "up",
        },
    ])


# ── Sentiment data ───────────────────────────────────────────────────────────
@app.route("/api/sentiment")
def api_sentiment():
    labels = _make_date_series(8)
    return jsonify({
        "summary": {"positive": 64, "neutral": 22, "negative": 14},
        "trend": {
            "labels": labels,
            "positive": [58, 61, 63, 60, 65, 68, 70, 64],
            "neutral":  [24, 22, 21, 24, 20, 18, 19, 22],
            "negative": [18, 17, 16, 16, 15, 14, 11, 14],
        },
        "keywords": [
            {"word": "Innovation",  "weight": 95, "sentiment": "positive"},
            {"word": "Growth",      "weight": 88, "sentiment": "positive"},
            {"word": "AI",          "weight": 92, "sentiment": "positive"},
            {"word": "Disruption",  "weight": 74, "sentiment": "neutral"},
            {"word": "Regulation",  "weight": 68, "sentiment": "negative"},
            {"word": "Investment",  "weight": 82, "sentiment": "positive"},
            {"word": "Competition", "weight": 71, "sentiment": "neutral"},
            {"word": "Layoffs",     "weight": 55, "sentiment": "negative"},
            {"word": "Partnership", "weight": 78, "sentiment": "positive"},
            {"word": "Funding",     "weight": 84, "sentiment": "positive"},
        ],
        "reviews": [
            {"author": "Sarah K.", "role": "Analyst, Goldman Sachs",    "text": "The AI market intelligence is exceptional. Real-time data quality is outstanding.", "score": 5, "sentiment": "positive"},
            {"author": "James L.", "role": "CTO, FinBridge",            "text": "Competitor tracking saved us weeks of manual research. Highly recommend.",        "score": 5, "sentiment": "positive"},
            {"author": "Priya M.", "role": "Researcher, BCG",           "text": "Good tool overall. The sentiment analysis could use more granular industry filters.", "score": 3, "sentiment": "neutral"},
            {"author": "Tom R.",   "role": "VP Strategy, CloudNova",    "text": "Report generation is a game changer for our quarterly board presentations.",       "score": 5, "sentiment": "positive"},
            {"author": "Nina W.",  "role": "Founder, HealthAI Startup", "text": "Pricing is steep for early-stage startups, but the quality justifies the cost.",    "score": 4, "sentiment": "positive"},
            {"author": "David C.", "role": "Director, Morgan Stanley",  "text": "Some data sources lag by 24h. Would prefer true real-time feeds for trading desks.", "score": 2, "sentiment": "negative"},
        ],
    })


# ── Industry news ────────────────────────────────────────────────────────────
@app.route("/api/news")
def api_news():
    return jsonify([
        {
            "id": 1, "category": "AI & ML",
            "title":   "OpenAI Launches GPT-5 with Advanced Reasoning Capabilities",
            "summary": "OpenAI has unveiled GPT-5, featuring a 3x improvement in complex reasoning tasks and a 200K context window, targeting enterprise research workflows.",
            "date": "2025-07-10", "read_time": "4 min", "trending": True,
        },
        {
            "id": 2, "category": "Electric Vehicles",
            "title":   "BYD Overtakes Tesla in Global EV Sales for Third Consecutive Quarter",
            "summary": "Chinese automaker BYD has once again outsold Tesla globally, driven by its affordable Seagull model and aggressive European expansion strategy.",
            "date": "2025-07-09", "read_time": "3 min", "trending": True,
        },
        {
            "id": 3, "category": "FinTech",
            "title":   "Stripe Raises $1.5B at $70B Valuation Ahead of Anticipated IPO",
            "summary": "Payment infrastructure giant Stripe has closed a new funding round, signalling a potential 2025 IPO as revenue growth accelerates past $15B ARR.",
            "date": "2025-07-08", "read_time": "5 min", "trending": False,
        },
        {
            "id": 4, "category": "HealthTech",
            "title":   "FDA Approves First AI-Powered Drug Discovery Platform for Clinical Use",
            "summary": "The FDA has granted breakthrough approval for an AI system that can identify novel drug candidates in weeks rather than years, marking a turning point for biopharma.",
            "date": "2025-07-07", "read_time": "6 min", "trending": True,
        },
        {
            "id": 5, "category": "CleanEnergy",
            "title":   "Solar Panel Efficiency Record Broken at 47.6% by MIT Research Team",
            "summary": "A new multi-junction solar cell architecture developed at MIT has shattered the previous efficiency record, potentially halving the cost of utility-scale solar farms.",
            "date": "2025-07-06", "read_time": "4 min", "trending": False,
        },
        {
            "id": 6, "category": "Cybersecurity",
            "title":   "Global Ransomware Attacks Up 67% in H1 2025 — Report",
            "summary": "CrowdStrike's mid-year threat report reveals a sharp rise in AI-assisted ransomware targeting critical infrastructure, supply chains, and healthcare networks.",
            "date": "2025-07-05", "read_time": "5 min", "trending": False,
        },
        {
            "id": 7, "category": "SaaS",
            "title":   "Salesforce Agentforce Surpasses 1 Million Autonomous AI Agent Deployments",
            "summary": "Salesforce's Agentforce platform has crossed 1M enterprise AI agent deployments, establishing itself as the dominant player in the agentic CRM space.",
            "date": "2025-07-04", "read_time": "3 min", "trending": True,
        },
        {
            "id": 8, "category": "AI & ML",
            "title":   "IBM watsonx.ai Adds Real-Time Market Analysis Capabilities",
            "summary": "IBM has expanded its watsonx.ai platform with new market intelligence modules, enabling enterprises to automate competitor analysis and trend detection workflows.",
            "date": "2025-07-03", "read_time": "4 min", "trending": True,
        },
    ])


# ── Reports list ─────────────────────────────────────────────────────────────
@app.route("/api/reports")
def api_reports():
    return jsonify([
        {"id": 1,  "title": "Global AI Market Outlook Q3 2025",             "industry": "AI & ML",           "date": "2025-07-10", "pages": 42, "status": "ready",      "size": "3.2 MB"},
        {"id": 2,  "title": "Electric Vehicle Competitive Landscape",        "industry": "EV",                "date": "2025-07-08", "pages": 38, "status": "ready",      "size": "2.8 MB"},
        {"id": 3,  "title": "FinTech Disruption Index 2025",                 "industry": "FinTech",           "date": "2025-07-06", "pages": 55, "status": "ready",      "size": "4.1 MB"},
        {"id": 4,  "title": "Healthcare AI Adoption Benchmark",              "industry": "HealthTech",        "date": "2025-07-04", "pages": 29, "status": "ready",      "size": "2.1 MB"},
        {"id": 5,  "title": "Consumer Sentiment – Tech Sector H1 2025",     "industry": "Technology",        "date": "2025-07-02", "pages": 31, "status": "ready",      "size": "2.4 MB"},
        {"id": 6,  "title": "Cybersecurity Market Size & Forecast",          "industry": "Cybersecurity",     "date": "2025-06-30", "pages": 47, "status": "ready",      "size": "3.7 MB"},
        {"id": 7,  "title": "SaaS Growth Leaders – Mid-Market Analysis",     "industry": "SaaS",              "date": "2025-06-28", "pages": 33, "status": "ready",      "size": "2.6 MB"},
        {"id": 8,  "title": "CleanEnergy Investment Trends Q2 2025",         "industry": "CleanEnergy",       "date": "2025-06-26", "pages": 22, "status": "processing", "size": "—"},
        {"id": 9,  "title": "Startup Ecosystem — Asia Pacific 2025",         "industry": "Startups",          "date": "2025-06-24", "pages": 60, "status": "ready",      "size": "5.0 MB"},
        {"id": 10, "title": "Autonomous Vehicles Regulatory Landscape",      "industry": "Automotive",        "date": "2025-06-22", "pages": 44, "status": "ready",      "size": "3.4 MB"},
    ])


# ── AI Chat endpoint (placeholder – wire to watsonx.ai here) ────────────────
@app.route("/api/chat", methods=["POST"])
def api_chat():
    data    = request.get_json(force=True)
    message = data.get("message", "").strip()

    # TODO: Replace the block below with IBM watsonx.ai API call
    canned = {
        "ev":           "The global electric vehicle market is projected to reach **$1.3 trillion by 2030**, growing at a CAGR of 24.3%. Key drivers include government incentives, battery cost reductions (now below $100/kWh), and expanding charging infrastructure. BYD currently leads in volume, while Tesla leads in revenue. China represents 60% of global EV sales.",
        "tesla":        "**Tesla vs BYD Comparison:**\n\n• Revenue: Tesla $96.8B vs BYD $84.9B\n• Units sold: BYD leads with 1.76M vs Tesla's 1.81M\n• Margin: Tesla gross margin 17.4% vs BYD 17.0%\n• R&D spend: Tesla $3.97B vs BYD $5.5B\n• Key differentiator: Tesla leads in software & autonomy; BYD leads in vertical integration & affordability.",
        "ai":           "The AI industry is experiencing unprecedented growth, with the global market expected to hit **$1.8 trillion by 2030** (CAGR 37.3%). Key trends:\n\n1. **Agentic AI** — autonomous agents replacing workflows\n2. **Multimodal Models** — vision + text + code integration\n3. **Edge AI** — on-device inference for privacy\n4. **AI Regulation** — EU AI Act enforcement begins 2025\n5. **Open-source vs Proprietary** — Meta Llama challenging OpenAI",
        "healthcare":   "**Healthcare Startup Opportunities 2025:**\n\n• **AI Diagnostics** – $45B TAM, 68% of hospitals still use manual reading\n• **Mental Health Tech** – Demand up 340% post-pandemic, supply gap massive\n• **Remote Patient Monitoring** – $175B market, payer reimbursement expanding\n• **Drug Discovery AI** – 10× speed improvement, multiple FDA approvals in pipeline\n• **Clinical Documentation AI** – $8B market, physicians spending 2hr/day on notes",
        "competitor":   "**Competitor Analysis Framework:**\n\nI've analyzed 142 companies in your target sector. Top insights:\n\n• **Market leader** OpenAI holds 31.5% share but faces margin pressure\n• **Fast mover** Anthropic grew 180% YoY — watch for enterprise deals\n• **Underdog** Mistral AI gaining developer mindshare in EU due to GDPR compliance\n• **Recommendation**: Target the mid-market segment ($50M–$500M revenue companies) where AI adoption lags by 2–3 years vs enterprise",
    }

    lower = message.lower()
    response = "I'm analyzing your query about **\"" + message + "\"**...\n\nBased on current market intelligence data, this sector shows significant activity. For a detailed analysis, try asking about a specific industry, company pair, or market opportunity. Example: *\"Analyze the AI market\"* or *\"Compare Tesla and BYD\"*."

    if any(k in lower for k in ["ev", "electric vehicle", "byd", "tesla vs"]):
        response = canned["ev"] if "byd" not in lower and "compare" not in lower else canned["tesla"]
    elif any(k in lower for k in ["compare tesla", "tesla and byd", "tesla vs byd"]):
        response = canned["tesla"]
    elif any(k in lower for k in ["ai trend", "ai industry", "artificial intelligence"]):
        response = canned["ai"]
    elif any(k in lower for k in ["healthcare", "health", "medical", "pharma"]):
        response = canned["healthcare"]
    elif any(k in lower for k in ["competitor", "competitive", "swot", "analysis"]):
        response = canned["competitor"]

    return jsonify({
        "response":  response,
        "timestamp": datetime.now().isoformat(),
        "sources":   ["Bloomberg Intelligence", "Statista 2025", "IBISWorld", "Crunchbase Pro"],
        "model":     "MarketMind-AI / watsonx.ai (placeholder)",
    })


# ── Trending industries ──────────────────────────────────────────────────────
@app.route("/api/trends/industries")
def api_trends_industries():
    return jsonify([
        {"name": "Artificial Intelligence", "growth": 42.7,  "market_size": "$621B",  "trend": "up",   "color": "#3b82f6"},
        {"name": "Electric Vehicles",        "growth": 34.2,  "market_size": "$388B",  "trend": "up",   "color": "#06b6d4"},
        {"name": "Cybersecurity",            "growth": 21.4,  "market_size": "$266B",  "trend": "up",   "color": "#8b5cf6"},
        {"name": "FinTech",                  "growth": 18.9,  "market_size": "$340B",  "trend": "up",   "color": "#10b981"},
        {"name": "HealthTech",               "growth": 15.3,  "market_size": "$280B",  "trend": "up",   "color": "#f59e0b"},
        {"name": "CleanEnergy",              "growth": 29.6,  "market_size": "$195B",  "trend": "up",   "color": "#22c55e"},
        {"name": "SaaS",                     "growth": 12.8,  "market_size": "$317B",  "trend": "stable","color": "#6366f1"},
        {"name": "Semiconductors",           "growth": 9.2,   "market_size": "$574B",  "trend": "stable","color": "#ec4899"},
    ])


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
