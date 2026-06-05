# 🤖 Agentic Consultant

A multi-agent AI system that thinks like a McKinsey consultant. Describe your business problem — 7 specialized AI agents research, analyze, debate, and deliver a structured strategic recommendation.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-latest-green)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-teal)
![Gemini](https://img.shields.io/badge/Gemini-1.5_Flash-orange)

---

## 🎯 What It Does

You input a business problem. The system runs it through a pipeline of 7 agents:

```
Your Problem
     ↓
┌─────────────────────────────────────────────────────────────┐
│  Intake → Research → Framework → Options → Critic → Rec → Report  │
└─────────────────────────────────────────────────────────────┘
     ↓
Structured Consulting Report
```

Each agent has a distinct role — no generic ChatGPT summaries. The Critic agent actively challenges every option. The Recommendation agent justifies its final call against all prior analysis.

---

## 🤖 Agent Pipeline

| # | Agent | Role |
|---|---|---|
| 1 | **Intake** | Structures and clarifies the raw problem |
| 2 | **Research** | Searches web for real market data and trends |
| 3 | **Framework** | Applies SWOT, Porter's Five Forces, Jobs-To-Be-Done |
| 4 | **Options** | Generates 3 genuinely distinct strategic paths |
| 5 | **Critic** | Stress-tests each option — finds every flaw |
| 6 | **Recommendation** | Makes final call with roadmap and success metrics |
| 7 | **Report** | Assembles everything into a structured report |

---

## 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| LLM | Gemini 2.5 Flash (free API) |
| Agent Orchestration | LangGraph |
| Backend | FastAPI + Pydantic |
| Web Search | Tavily API (free tier) |
| Frontend | Streamlit |

---

## 📁 Project Structure

```
agentic-consultant/
├── backend/
│   ├── main.py              # FastAPI app — entry point
│   ├── schemas.py           # Pydantic request/response models
│   ├── graph/
│   │   ├── state.py         # Shared state passed between all agents
│   │   ├── nodes.py         # All 7 agent implementations
│   │   └── graph.py         # LangGraph pipeline builder
│   └── tools/
│       └── search.py        # Tavily web search tool
├── frontend/
│   └── app.py               # Streamlit UI
├── .env                     # API keys (never push this)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/agentic-consultant.git
cd agentic-consultant
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        
venv\Scripts\activate           
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get free API keys

**Gemini (Google AI Studio)**
- Go to: https://aistudio.google.com/app/apikey
- Create API key — free, no credit card needed

**Tavily (Web Search)**
- Go to: https://tavily.com
- Sign up — free tier gives 1000 searches/month

### 5. Add API keys to .env
```bash
GOOGLE_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

---

## 🚀 Running the Project

You need **two terminals** running simultaneously.

**Terminal 1 — Start the backend:**
```bash
uvicorn backend.main:app --reload
```
Backend runs at: http://localhost:8000

**Terminal 2 — Start the frontend:**
```bash
streamlit run frontend/app.py
```
Frontend runs at: http://localhost:8501

### API Documentation
FastAPI auto-generates interactive docs at:
```
http://localhost:8000/docs
```

---

## 💡 Example Usage

**Input:**
- Problem: *"Our B2B SaaS product has 8% monthly churn and we don't understand why"*
- Industry: *B2B SaaS*
- Company Size: *Startup (1-10)*
- Goal: *Reduce churn below 3% within 6 months*

**Output:**
- Market research on SaaS churn trends
- SWOT analysis specific to your situation
- 3 strategic options with pros/cons
- Critical review of each option
- Final recommendation with 3-phase roadmap
- Success metrics and KPIs

---

## 🔧 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check if API is running |
| GET | `/health` | Health check |
| POST | `/consult` | Run full consulting analysis |

**POST /consult request body:**
```json
{
  "problem": "string",
  "industry": "string",
  "company_size": "string",
  "goal": "string"
}
```

---

## ⚠️ Important Notes

- Analysis takes **60-90 seconds** — this is normal, 7 agents are running sequentially
- Never push your `.env` file to GitHub
- Free Gemini API has rate limits — if you hit them, wait 60 seconds and retry
- Tavily free tier: 1000 searches/month

---

## 🗺️ Roadmap

- [ ] Streaming agent outputs in real time
- [ ] PDF report export
- [ ] Conversation memory across sessions
- [ ] Support for OpenAI / Claude as LLM alternatives
- [ ] Deploy to Railway / Render

---

## 👤 Author

Built by Aero — AI Engineer  
GitHub: [@AkashAero1](https://github.com/AkashAero1)