import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from backend.graph.state import ConsultantState
from backend.tools.search import web_search

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

def extract_text(response) -> str:
    content = response.content
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "\n".join(parts)
    return str(content)

def intake_agent(state: ConsultantState) -> ConsultantState:
    prompt = f"""
You are a senior business consultant doing an intake assessment.

Client provided the following:
- Problem: {state['problem']}
- Industry: {state['industry']}
- Company Size: {state['company_size']}
- Goal: {state['goal']}

Your job:
1. Restate the problem clearly and precisely
2. Identify the core business challenge
3. List 3-5 key questions this engagement must answer
4. Define what success looks like

Be concise and structured. Use bullet points.
"""
    response = llm.invoke(prompt)
    state["current_stage"] = "intake"
    state["problem"] = extract_text(response)
    return state


def research_agent(state: ConsultantState) -> ConsultantState:
    search_query = f"{state['industry']} market trends challenges opportunities 2024 2025"
    search_results = web_search(search_query)

    prompt = f"""
You are a research analyst at a top consulting firm.

Business Problem: {state['problem']}
Industry: {state['industry']}

Here are web search results about this industry:
{search_results}

Your job:
1. Summarize the 5 most relevant market trends
2. Identify top 3 threats in this industry
3. Identify top 3 opportunities
4. Note any relevant data points or statistics
5. Mention key competitors or market players if relevant

Be factual, concise, and cite sources where possible.
"""
    response = llm.invoke(prompt)
    state["research_findings"] = extract_text(response)
    state["current_stage"] = "research"
    return state


def framework_agent(state: ConsultantState) -> ConsultantState:
    prompt = f"""
You are a strategy consultant expert in business frameworks.

Business Problem: {state['problem']}
Industry: {state['industry']}
Research Findings: {state['research_findings']}

Apply the following frameworks to this situation:

1. **SWOT Analysis** — Strengths, Weaknesses, Opportunities, Threats
2. **Porter's Five Forces** — briefly assess competitive dynamics
3. **Jobs-To-Be-Done** — what is the customer really trying to accomplish?

For each framework, provide specific insights relevant to THIS problem.
Do not give generic textbook definitions — apply them directly.
"""
    response = llm.invoke(prompt)
    state["frameworks_applied"] = extract_text(response)
    state["current_stage"] = "framework"
    return state



def options_agent(state: ConsultantState) -> ConsultantState:
    prompt = f"""
You are a senior strategy consultant generating strategic options.

Business Problem: {state['problem']}
Research: {state['research_findings']}
Framework Analysis: {state['frameworks_applied']}
Goal: {state['goal']}

Generate exactly 3 distinct strategic options. For each option:
- Give it a clear name
- Describe what it involves (2-3 sentences)
- List pros (3 points)
- List cons (3 points)
- Estimate timeline and resource requirement
- Rate risk level: Low / Medium / High

Make sure the 3 options are genuinely different approaches, not variations of the same idea.
"""
    response = llm.invoke(prompt)
    options_text = extract_text(response)
    state["strategic_options"] = [options_text]  
    state["current_stage"] = "options"
    return state


def critic_agent(state: ConsultantState) -> ConsultantState:
    prompt = f"""
You are a devil's advocate consultant. Your job is to stress-test strategic options.

Business Problem: {state['problem']}
Strategic Options Proposed: {state['strategic_options'][0]}

For each option, identify:
1. The single biggest flaw or assumption
2. What could go wrong in execution
3. What this option ignores or underestimates
4. Under what conditions would this option fail completely

Be brutally honest. Do not soften your critique.
After critiquing all options, state which option survives scrutiny best and why.
"""
    response = llm.invoke(prompt)
    state["critiques"] = extract_text(response)
    state["current_stage"] = "critic"
    return state



def recommendation_agent(state: ConsultantState) -> ConsultantState:
    prompt = f"""
You are the lead partner at a top consulting firm delivering final recommendations.

Full Context:
- Problem: {state['problem']}
- Industry: {state['industry']}
- Goal: {state['goal']}
- Research: {state['research_findings']}
- Framework Analysis: {state['frameworks_applied']}
- Options: {state['strategic_options'][0]}
- Critiques: {state['critiques']}

Deliver a final recommendation:
1. **Recommended Strategy** — state clearly which option (or hybrid) you recommend
2. **Rationale** — why this, given everything above
3. **Implementation Roadmap** — 3 phases with timeline
4. **Key Risks to Monitor** — top 3
5. **Success Metrics** — how will we know it's working?
6. **Executive Summary** — 3 sentences max, boardroom-ready

Write this as a professional consultant would present to a CEO.
"""
    response = llm.invoke(prompt)
    state["final_recommendation"] = extract_text(response)
    state["current_stage"] = "recommendation"
    return state



def report_generator(state: ConsultantState) -> ConsultantState:
    report = f"""
# 📊 Agentic Consultant Report

---

## 1. Problem Statement
{state['problem']}

---

## 2. Research & Market Intelligence
{state['research_findings']}

---

## 3. Framework Analysis
{state['frameworks_applied']}

---

## 4. Strategic Options
{state['strategic_options'][0]}

---

## 5. Critical Review
{state['critiques']}

---

## 6. Final Recommendation
{state['final_recommendation']}

"""
    state["report"] = report
    state["current_stage"] = "complete"
    return state
