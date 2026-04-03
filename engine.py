"""
startup_analyst/engine.py

Core multi-agent orchestration engine.
Uses Anthropic SDK directly (no LangChain dependency — cleaner, faster, more controllable).

Architecture Note:
  LangChain adds abstraction overhead that often hurts debuggability in multi-agent systems.
  We use direct Anthropic API calls with a state machine orchestrator instead.
  This gives full control over agent sequencing, memory, and revision loops.
"""

import json
import os
from typing import Any
import anthropic

from agents.prompts import (
    ORCHESTRATOR_SYSTEM,
    RESEARCH_AGENT_SYSTEM,
    ANALYST_AGENT_SYSTEM,
    STRATEGY_AGENT_SYSTEM,
    CRITIC_AGENT_SYSTEM,
    REPORT_AGENT_SYSTEM,
)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
MAX_REVISION_LOOPS = 2


# ─────────────────────────────────────────────
# SHARED STATE
# ─────────────────────────────────────────────
def init_state(idea: str) -> dict:
    return {
        "idea": idea,
        "research": {},
        "analysis": {},
        "strategy": {},
        "critique": {},
        "report": "",
        "revision_count": 0,
        "agent_log": [],
        "final_recommendation": None,
        "status": "running",
    }


# ─────────────────────────────────────────────
# AGENT CALLER
# ─────────────────────────────────────────────
def call_agent(
    system_prompt: str,
    user_message: str,
    agent_name: str,
    expect_json: bool = True,
) -> Any:
    """
    Calls a single agent with a system prompt and user message.
    Returns parsed JSON dict or raw string depending on expect_json flag.
    """
    print(f"\n[{agent_name.upper()}] Running...")

    messages = [{"role": "user", "content": user_message}]

    if expect_json:
        messages[0]["content"] += (
            "\n\nIMPORTANT: Return ONLY valid JSON. "
            "No preamble, no markdown fences, no explanation outside the JSON object."
        )

    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        messages=messages,
    )

    raw = response.content[0].text.strip()

    if expect_json:
        # Strip markdown fences if model included them anyway
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            print(f"[{agent_name}] JSON parse error: {e}")
            return {"error": "json_parse_failed", "raw": raw}

    return raw


# ─────────────────────────────────────────────
# INDIVIDUAL AGENTS
# ─────────────────────────────────────────────
def run_research_agent(state: dict) -> dict:
    prompt = f"""
Research this startup idea comprehensively:

IDEA: {state['idea']}

Apply your full research methodology. Return structured JSON as specified.
"""
    result = call_agent(RESEARCH_AGENT_SYSTEM, prompt, "research_agent")
    state["research"] = result
    state["agent_log"].append({"agent": "research", "status": "complete"})
    return state


def run_analyst_agent(state: dict) -> dict:
    prompt = f"""
Analyze this startup using the research data provided below.

IDEA: {state['idea']}

RESEARCH DATA:
{json.dumps(state['research'], indent=2)}

Produce your quantitative analysis and financial modeling. Return structured JSON as specified.
"""
    result = call_agent(ANALYST_AGENT_SYSTEM, prompt, "analyst_agent")
    state["analysis"] = result
    state["agent_log"].append({"agent": "analyst", "status": "complete"})
    return state


def run_strategy_agent(state: dict) -> dict:
    prompt = f"""
Evaluate the strategic position of this startup.

IDEA: {state['idea']}

RESEARCH DATA:
{json.dumps(state['research'], indent=2)}

QUANTITATIVE ANALYSIS:
{json.dumps(state['analysis'], indent=2)}

Apply chain-of-thought reasoning. Return structured JSON as specified.
"""
    result = call_agent(STRATEGY_AGENT_SYSTEM, prompt, "strategy_agent")
    state["strategy"] = result
    state["agent_log"].append({"agent": "strategy", "status": "complete"})
    return state


def run_critic_agent(state: dict) -> dict:
    prompt = f"""
You have received the following analysis of a startup idea. Tear it apart.

IDEA: {state['idea']}

RESEARCH AGENT OUTPUT:
{json.dumps(state['research'], indent=2)}

ANALYST AGENT OUTPUT:
{json.dumps(state['analysis'], indent=2)}

STRATEGY AGENT OUTPUT:
{json.dumps(state['strategy'], indent=2)}

Find every flaw. Score each agent. Flag revisions if needed. Return structured JSON.
"""
    result = call_agent(CRITIC_AGENT_SYSTEM, prompt, "critic_agent")
    state["critique"] = result
    state["agent_log"].append({"agent": "critic", "status": "complete"})
    return state


def run_report_agent(state: dict) -> dict:
    prompt = f"""
Write the final VC-grade investment memo and pitch deck outline.

IDEA: {state['idea']}

RESEARCH:
{json.dumps(state['research'], indent=2)}

ANALYSIS:
{json.dumps(state['analysis'], indent=2)}

STRATEGY:
{json.dumps(state['strategy'], indent=2)}

CRITIC REVIEW:
{json.dumps(state['critique'], indent=2)}

Integrate the critic's concerns into the memo. Produce a complete markdown document.
"""
    result = call_agent(REPORT_AGENT_SYSTEM, prompt, "report_agent", expect_json=False)
    state["report"] = result
    state["agent_log"].append({"agent": "report", "status": "complete"})
    return state


# ─────────────────────────────────────────────
# ORCHESTRATOR (STATE MACHINE)
# ─────────────────────────────────────────────
def orchestrate(idea: str, progress_callback=None) -> dict:
    """
    Main orchestration loop.
    Runs agents in sequence, handles critic revision loops.
    progress_callback(step: str, state: dict) called after each agent.
    """
    state = init_state(idea)

    def notify(step):
        if progress_callback:
            progress_callback(step, state)

    # ── Step 1: Research
    state = run_research_agent(state)
    notify("research_complete")

    # ── Step 2: Analysis
    state = run_analyst_agent(state)
    notify("analysis_complete")

    # ── Step 3: Strategy
    state = run_strategy_agent(state)
    notify("strategy_complete")

    # ── Revision Loop ──────────────────────────────
    while state["revision_count"] <= MAX_REVISION_LOOPS:
        state = run_critic_agent(state)
        notify("critique_complete")

        critique = state["critique"]
        revisions = critique.get("revision_required", {})

        needs_revision = any(revisions.values())
        if not needs_revision or state["revision_count"] >= MAX_REVISION_LOOPS:
            break

        state["revision_count"] += 1
        print(f"\n[ORCHESTRATOR] Revision loop {state['revision_count']} triggered.")

        if revisions.get("research_agent"):
            state["research"]["revision_notes"] = critique.get("research_issues", [])
            state = run_research_agent(state)
            notify("research_revised")

        if revisions.get("analyst_agent"):
            state["analysis"]["revision_notes"] = critique.get("analyst_issues", [])
            state = run_analyst_agent(state)
            notify("analysis_revised")

        if revisions.get("strategy_agent"):
            state["strategy"]["revision_notes"] = critique.get("strategy_issues", [])
            state = run_strategy_agent(state)
            notify("strategy_revised")

    # ── Step 5: Final Report
    state = run_report_agent(state)
    notify("report_complete")

    # ── Final Recommendation
    strategy_rec = state["strategy"].get("strategic_recommendation", "WATCH")
    critic_quality = state["critique"].get("overall_analysis_quality", "acceptable")
    fatal_flaws = state["critique"].get("fatal_flaws", [])

    if fatal_flaws and len(fatal_flaws) > 1:
        state["final_recommendation"] = "PASS"
    elif strategy_rec in ("STRONG_INVEST", "INVEST") and critic_quality in ("excellent", "good"):
        state["final_recommendation"] = "INVEST"
    elif strategy_rec == "PASS":
        state["final_recommendation"] = "PASS"
    else:
        state["final_recommendation"] = "WATCH"

    state["status"] = "complete"
    notify("complete")

    return state


# ─────────────────────────────────────────────
# CLI ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    idea = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Enter startup idea: ")

    def progress(step, state):
        rec = state.get("final_recommendation", "—")
        print(f"  ✓ {step} | Recommendation so far: {rec}")

    result = orchestrate(idea, progress_callback=progress)

    print("\n" + "═" * 60)
    print(f"FINAL RECOMMENDATION: {result['final_recommendation']}")
    print("═" * 60)
    print("\n── INVESTMENT MEMO ──\n")
    print(result["report"])

    # Save outputs
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/state.json", "w") as f:
        json.dump({k: v for k, v in result.items() if k != "report"}, f, indent=2)
    with open("outputs/memo.md", "w") as f:
        f.write(result["report"])

    print("\n✓ Outputs saved to outputs/state.json and outputs/memo.md")
