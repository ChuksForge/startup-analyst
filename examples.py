# Startup Analyst — Example Outputs
# 3 realistic user inputs with representative agent outputs

# ─────────────────────────────────────────────
# EXAMPLE 1
# Input: "AI-powered legal contract review for SMBs"
# ─────────────────────────────────────────────

EXAMPLE_1_RESEARCH = {
    "idea": "AI-powered legal contract review for SMBs",
    "tam_usd_billions": 8.4,
    "sam_usd_billions": 2.1,
    "som_usd_millions": 85,
    "growth_rate_pct": 34.2,
    "market_stage": "growing",
    "competitors": [
        {
            "name": "Ironclad",
            "funding_usd_millions": 333,
            "founded_year": 2014,
            "positioning": "Enterprise CLM platform",
            "key_weakness": "Priced out of SMB market ($50k+/yr)"
        },
        {
            "name": "Spellbook",
            "funding_usd_millions": 10.6,
            "founded_year": 2022,
            "positioning": "GPT-4 contract review inside Word",
            "key_weakness": "Word-only, no standalone workflow"
        },
        {
            "name": "ContractPodAi",
            "funding_usd_millions": 55,
            "founded_year": 2012,
            "positioning": "Mid-market CLM",
            "key_weakness": "Complex implementation, 6-month onboarding"
        }
    ],
    "customer_segments": [
        "SaaS startups (< $10M ARR) reviewing vendor contracts",
        "Freelance consultants needing NDA/SOW review",
        "Real estate agencies handling lease agreements",
        "E-commerce brands needing supplier contracts reviewed"
    ],
    "regulatory_flags": [
        "Unauthorized practice of law (UPL) risk — must disclaim AI as non-legal advice",
        "GDPR/SOC2 compliance required for contract data storage",
        "State bar association monitoring of LegalTech products"
    ],
    "key_trends": [
        "LLMs now achieve 94%+ accuracy on contract clause extraction (Stanford 2024)",
        "67% of SMBs report signing contracts without legal review due to cost",
        "Legal AI investment hit $1.2B in 2024 — up 3x from 2022",
        "Rise of 'legal ops' function in growth-stage startups"
    ],
    "recent_news": [
        "Harvey AI raised $100M Series B at $1.5B valuation (Oct 2024) — validates legal AI market",
        "OpenAI launched custom GPT for legal teams (Nov 2024)",
        "ABA released legal AI ethics guidelines (Dec 2024)"
    ],
    "sources": [
        "Grand View Research — Legal AI Market Report 2024",
        "CB Insights Legal Tech State of the Market 2024",
        "Stanford CodeX Legal Technology Index"
    ],
    "research_confidence": "high",
    "data_gaps": ["No public data on Spellbook's revenue or churn rate"]
}

EXAMPLE_1_ANALYSIS = {
    "opportunity_score": 74,
    "opportunity_score_rationale": "Large and growing market with clear underserved segment (SMBs). High data confidence. Tempered by fierce competition and UPL regulatory risk.",
    "competitive_intensity": "high",
    "porter_scores": {
        "supplier_power": 3,
        "buyer_power": 2,
        "threat_of_substitutes": 4,
        "threat_of_new_entrants": 5,
        "competitive_rivalry": 4
    },
    "unit_economics": {
        "estimated_ltv_usd": 4200,
        "estimated_cac_usd": 380,
        "ltv_cac_ratio": 11.1,
        "payback_months": 4.3,
        "gross_margin_pct_estimated": 78
    },
    "revenue_projections": {
        "year1": {"bear": 180000, "base": 420000, "bull": 890000},
        "year2": {"bear": 610000, "base": 1800000, "bull": 4200000},
        "year3": {"bear": 1400000, "base": 5600000, "bull": 14000000}
    },
    "key_assumptions": [
        "ASSUMED: $149/mo SMB pricing based on comparable tools",
        "ASSUMED: 12-month average contract duration",
        "ASSUMED: 85% gross margin for SaaS with AI inference costs",
        "DATA: 34% YoY market growth from Grand View Research"
    ],
    "benchmarks": [
        {"metric": "LTV:CAC", "startup_estimate": "11.1x", "industry_standard": "3x+", "verdict": "above"},
        {"metric": "Gross Margin", "startup_estimate": "78%", "industry_standard": "70-80%", "verdict": "inline"},
        {"metric": "Payback Period", "startup_estimate": "4.3mo", "industry_standard": "12-18mo SaaS", "verdict": "above"}
    ],
    "analyst_flags": [
        "LTV:CAC ratio of 11x looks optimistic — SMB churn often 2-3x higher than assumed",
        "AI inference costs will compress margins as usage scales",
        "Year 3 bull case requires dominant market position — unlikely given Ironclad's resources"
    ]
}

EXAMPLE_1_STRATEGY = {
    "business_model_verdict": "viable",
    "business_model_rationale": "Usage-based + seat licensing hybrid fits SMB buying patterns. Contract review is a clear, measurable value delivery event. Willingness to pay is validated by attorney hourly rates ($300-500/hr).",
    "monetization_strategy": {
        "primary_model": "Freemium → $49/mo Starter → $149/mo Pro → $399/mo Team",
        "pricing_power": "medium",
        "willingness_to_pay_evidence": "SMBs pay $200-800 per contract for attorney review. Saving $400/contract creates clear ROI narrative."
    },
    "moat_analysis": {
        "moat_type": ["data_flywheel", "switching_costs"],
        "moat_strength": "weak",
        "moat_rationale": "Weak moat in early stages. Data flywheel builds as proprietary contract corpus grows. Switching costs increase if integrated into customer workflows. However, LLM commoditization threatens differentiation."
    },
    "gtm_strategy": {
        "primary_channel": "Product-led growth via freemium + legal influencer partnerships",
        "path_to_100_customers": "1) Launch free tier for solo founders on X/LinkedIn 2) Partner with startup incubators/accelerators 3) Build Notion/Slack integrations for discovery 4) Referral program with accountants and CFOs",
        "gtm_confidence": "medium"
    },
    "founder_market_fit_signals": [
        "Legal background + technical ability (rare combo)",
        "Personal experience of the pain as a founder",
        "Network into startup community for early GTM"
    ],
    "risk_matrix": [
        {
            "risk": "UPL regulatory action from state bar associations",
            "probability": "medium",
            "impact": "high",
            "mitigation": "Explicit AI disclaimers, no 'legal advice' language, advisory attorney on board"
        },
        {
            "risk": "OpenAI / Anthropic builds native legal review into ChatGPT/Claude",
            "probability": "high",
            "impact": "high",
            "mitigation": "Deep workflow integration, proprietary training data, move upmarket to legal ops"
        },
        {
            "risk": "SMB customer churn due to one-time use pattern",
            "probability": "high",
            "impact": "medium",
            "mitigation": "Contract lifecycle management features to drive recurring engagement"
        },
        {
            "risk": "Data breach of confidential contracts — existential trust risk",
            "probability": "low",
            "impact": "high",
            "mitigation": "SOC2 Type II from day 1, end-to-end encryption, no training on customer data"
        }
    ],
    "strategic_recommendation": "WATCH",
    "reasoning_chain": "First, I consider the market: large, growing, underserved SMB segment — genuinely compelling. However, the competitive environment is intensifying rapidly. Harvey ($1.5B valuation) and OpenAI entering the space creates existential platform risk. The moat is weak at seed stage. The GTM through PLG is sensible but requires strong community execution. The regulatory risk is manageable but not trivial. Conclusion: the idea is sound but timing is dangerous without a defensible angle."
}

EXAMPLE_1_CRITIQUE = {
    "research_score": 8,
    "research_issues": ["No data on Spellbook churn/retention", "Missing pricing data for mid-market competitors"],
    "analyst_score": 6,
    "analyst_issues": [
        "LTV:CAC of 11x is fantasy for SMB SaaS — SMB churn rates are typically 15-20% annually",
        "Year 3 bull case of $14M ARR assumes 93 enterprise customers at $12k/yr — unfounded",
        "Gross margin of 78% may be too high once inference costs are factored at scale"
    ],
    "strategy_score": 7,
    "strategy_issues": ["GTM plan lacks specific influencer names or partnership terms", "Moat section too optimistic on data flywheel timeline"],
    "critical_blind_spots": [
        "OpenAI's GPT Store launched legal templates — direct threat not modeled",
        "Attorney resistance to AI-generated work (malpractice insurance implications)",
        "No analysis of customer concentration risk if top 10 customers churn"
    ],
    "steelman_bear_case": "Large incumbents (Microsoft, Google, Salesforce) will integrate contract review into existing SMB suites within 18 months, eliminating willingness to pay for a standalone tool. SMBs already pay for Office 365 and Salesforce — they won't add another subscription for a feature. The market collapses to a feature, not a company.",
    "revision_required": {
        "research_agent": False,
        "analyst_agent": True,
        "strategy_agent": False
    },
    "overall_analysis_quality": "good",
    "critic_confidence": "high",
    "fatal_flaws": [
        "No defensible moat identified beyond early-mover advantage",
        "Platform risk from OpenAI/Microsoft is existential and underweighted"
    ]
}

# ─────────────────────────────────────────────
# EXAMPLE 2
# Input: "Peer-to-peer battery storage marketplace for EV owners"
# ─────────────────────────────────────────────

EXAMPLE_2_SUMMARY = {
    "idea": "Peer-to-peer battery storage marketplace for EV owners",
    "final_recommendation": "WATCH",
    "opportunity_score": 62,
    "key_insight": "Technically feasible but regulatory grid interconnection rules create 18-36 month go-to-market delay in most US states. Pioneer markets: California, Texas deregulated zones.",
    "fatal_flaws": [
        "FERC Order 2222 implementation delays make 2025 launch legally complex in most states",
        "EV battery warranty void if used for V2G — manufacturer resistance unmodeled",
        "Chicken-and-egg marketplace problem: need EVs with V2G hardware (only Nissan Leaf, Ford F-150 Lightning today)"
    ],
    "competitive_landscape": "Fermata Energy, Nuvve, OhmConnect — all well-funded and 5+ years ahead on utility partnerships.",
    "strategic_recommendation": "WATCH — revisit in 12 months as V2G hardware proliferates with Tesla adding V2G in 2025."
}

# ─────────────────────────────────────────────
# EXAMPLE 3
# Input: "AI tax advisor for freelancers and gig economy workers"
# ─────────────────────────────────────────────

EXAMPLE_3_SUMMARY = {
    "idea": "AI tax advisor for freelancers and gig economy workers",
    "final_recommendation": "INVEST",
    "opportunity_score": 81,
    "key_insight": "59M freelancers in the US (2024). TurboTax Self-Employed charges $169/yr but has 1.2-star App Store reviews for UX. Clear willingness to pay, clear pain, weak incumbent defense.",
    "competitive_advantage": "Proactive year-round tax optimization (not just filing season) + integrations with Stripe, Paypal, Upwork APIs creates data moat incumbents lack.",
    "financial_highlights": {
        "tam_usd_billions": 11.2,
        "estimated_ltv_cac_ratio": 8.4,
        "year3_base_case_arr_usd_millions": 8.7
    },
    "risks": [
        "IRS API access changes could break core product",
        "Intuit legal pressure (they sued Credit Karma in acquisition battle)"
    ],
    "memo_excerpt": """
## Executive Summary
This is a rare combination: massive underserved market, demonstrably bad incumbents,
clear unit economics, and a PLG motion that can bootstrap to $1M ARR without enterprise sales.
The team needs deep tax domain expertise (enrolled agent or CPA co-founder is non-negotiable)
and an integration-first architecture from day one.

**Recommendation: INVEST at $8M pre-money seed, $2M check.**

## Investment Thesis
1. **Why this:** 59M freelancers overpay taxes by an estimated $3B/yr due to missed deductions
2. **Why now:** LLMs now pass the EA exam — AI tax advice is newly feasible at scale
3. **Why this team:** (Founder-market fit assessment required in DD)
"""
}


# ─────────────────────────────────────────────
# INTERACTION FLOW DOCUMENTATION
# ─────────────────────────────────────────────

INTERACTION_FLOW = """
## Startup Analyst — Interaction Flow

### Happy Path (no revisions needed)
User Input → Orchestrator Init → Research Agent → Analyst Agent → Strategy Agent
         → Critic Agent [scores all ≥ 6] → Report Agent → Final Memo + Recommendation

### Revision Path (critic triggers revision)
... → Critic Agent [analyst score = 4] → REVISION_REQUIRED: analyst_agent
    → Analyst Agent (with critic notes injected) → Critic Agent (re-review)
    → [if scores ≥ 6] → Report Agent → Final Memo

### Edge Cases
1. VAGUE INPUT: "something in AI"
   → Orchestrator asks clarifying question before dispatching agents
   → Or: research agent interprets broadly and notes ambiguity in data_gaps

2. ZERO DATA AVAILABLE: Niche market with no public data
   → Research agent returns research_confidence: "low"
   → Analyst agent flags all projections as HIGHLY_ASSUMED
   → Report includes prominent "DATA LIMITATIONS" section
   → Recommendation defaults to WATCH pending primary research

3. FATAL FLAW DETECTED: Critic finds regulatory blocker
   → fatal_flaws populated with > 1 item
   → Orchestrator forces PASS recommendation regardless of strategy score
   → Report memo includes "WHY WE PASSED" section

4. MAX REVISIONS HIT: After 2 loops, critic still unhappy
   → System proceeds to report with a "ANALYSIS LIMITATIONS" disclaimer
   → Recommendation downgraded by one tier (INVEST → WATCH, WATCH → PASS)

5. API ERROR / TIMEOUT:
   → State preserved up to last successful agent
   → Error surfaced in agent_log
   → Partial report generated with available data
"""
