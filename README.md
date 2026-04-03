# ⚡ Startup Analyst
### Autonomous Multi-Agent VC Intelligence System

> A team of AI agents that researches, stress-tests, and pitches startup ideas like a mini VC firm — producing full investment memos, SWOT analyses, and financial projections from a single idea description.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)](https://python.org)
[![Anthropic](https://img.shields.io/badge/Claude-Sonnet_4-orange?style=flat-square)](https://anthropic.com)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-red?style=flat-square&logo=streamlit)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## What It Does

Give it a startup idea in plain English. The system deploys five specialized AI agents in sequence, each with a distinct role and strict output schema. The result: a VC-grade investment memo, risk matrix, financial projections, and a final `INVEST / WATCH / PASS` recommendation.

```
"AI tax advisor for freelancers"
           ↓
  🔎 Research  →  📊 Analyst  →  🧠 Strategy  →  ⚖️ Critic  →  📝 Report
           ↓
  ✓ Investment Memo (Markdown)
  ✓ INVEST / WATCH / PASS Recommendation
  ✓ SWOT Analysis + Pitch Deck Outline
  ✓ Critic scores + Fatal flaw detection
```

---

## Architecture

### Agent Pipeline

| Agent | Role | Output |
|-------|------|--------|
| 🧭 **Orchestrator** | State machine controller. Routes agents, manages revision loops | Shared state object |
| 🔎 **Research Agent** | Market size, competitor discovery, trends, regulatory flags | Structured JSON with cited sources |
| 📊 **Data Analyst** | TAM/SAM/SOM modeling, unit economics, 3-year projections (bear/base/bull) | Financial JSON with assumptions flagged |
| 🧠 **Strategy Agent** | Business model viability, moat analysis, GTM, risk matrix | Chain-of-thought reasoning + structured JSON |
| ⚖️ **Critic Agent** | Adversarial review. Scores each agent 0–10. Triggers revision loops if score < 6 | Scores, fatal flaws, bear case |
| 📝 **Report Agent** | Compiles everything into a VC-grade investment memo + pitch deck outline | Full Markdown document |

### Design Decisions

**Why not LangChain?**  
LangChain's agent executor adds abstraction overhead and makes multi-agent state management hard to debug. I used a custom state machine with direct Anthropic SDK calls — full control, zero magic, easier to extend.

**Why structured JSON outputs for sub-agents?**  
Structured outputs enforce schema compliance, make inter-agent data passing deterministic, and allow the orchestrator to make routing decisions based on parsed fields (e.g., `revision_required`).

**Why a Critic Agent?**  
Without adversarial review, LLM agents are systematically overoptimistic. The critic is prompted as a contrarian partner specifically trained to kill bad deals. This dramatically improves memo quality and catches hallucinated numbers.

**Revision Loop (max 2)**  
The orchestrator re-runs flagged agents with the critic's notes injected into their context. After 2 loops, the system proceeds with a quality disclaimer to prevent infinite loops.

---

## Quickstart

### Prerequisites
- Python 3.10+
- Anthropic API key

### Install

```bash
git clone https://github.com/chuksforge/startup-analyst
cd startup-analyst
pip install -r requirements.txt
```

### Configure

```
# Add your ANTHROPIC_API_KEY to .env
```

### Run (CLI)

```bash
python engine.py "AI-powered legal contract review for SMBs"
```

Output saved to:
- `outputs/memo.md` — Full investment memo
- `outputs/state.json` — Complete agent state

### Run (Streamlit UI)

```bash
streamlit run app.py
```

---

## Example Outputs

### Input 1: Legal AI for SMBs
```
"AI-powered legal contract review for SMBs"
→ Recommendation: PASS
→ Opportunity Score: 72/100
→ Fatal Flaw:  Well-funded competitors can easily crush with pricing and features
→ LTV:CAC: 6x (flagged as misleading by critic)
```

### Input 2: EV Battery Marketplace
```
"Peer-to-peer battery storage marketplace for EV owners"
→ Recommendation: WATCH
→ Opportunity Score: 62/100
→ Fatal Flaw: FERC/V2G regulatory delay makes 2025 launch legally complex
→ Revisit: Q4 2025 as Tesla V2G hardware proliferates
```

### Input 3: Freelancer Tax AI
```
"AI tax advisor for freelancers and gig economy workers"
→ Recommendation: INVEST
→ Opportunity Score: 81/100
→ TAM: $11.2B | LTV:CAC: 8.4x | Year 3 Base ARR: $8.7M
→ Suggested Terms: $8M pre-money seed
```

---

## Project Structure

```
startup-analyst/
├── engine.py           # Orchestrator + all agent runners
├── app.py              # Streamlit UI
├── examples.py         # Example inputs/outputs + interaction flow docs
├── agents/
│   └── prompts.py      # All 6 system prompts
├── outputs/            # Generated memos + state (gitignored)
├── requirements.txt
├── demo/               # screenshots of Streamlit 
└── README.md
```

---

## Requirements

```
anthropic>=0.30.0
streamlit>=1.35.0
python-dotenv>=1.0.0
```

---

## Extending the System

### Add a new agent
1. Write a system prompt in `agents/prompts.py`
2. Add a `run_<name>_agent(state)` function in `engine.py`
3. Add the agent call to the `orchestrate()` state machine
4. Update the Streamlit pipeline display in `app.py`

---

## Limitations

- Research Agent uses Claude's training knowledge, not live web data (add a search API for production use)
- Financial projections are model estimates based on comparable benchmarks — not substitutes for real primary research
- Not legal or financial advice

---

## Built By

**ChuksForge** — AI Engineering Portfolio  
[chuksforge.github.io](https://chuksforge.github.io) · [GitHub](https://github.com/chuksforge)

---

## License

MIT
