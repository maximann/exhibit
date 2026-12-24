# Where AI is creating new needs: research synthesis (2026-12-23)

Four parallel research agents looked at the question from different angles:
- what businesses are struggling with as they adopt AI;
- the knock-on effects of AI coding agents;
- AI replacing paid human services in the real economy;
- the new infrastructure and security needs that agents create.

Each agent cited 2025–2026 sources; links are in the agents' transcripts. I judged the results against these criteria:
- a calm, bootstrapped company reaching $1.5–3M ARR;
- started solo and part-time;
- AI-heavy;
- fun to run;
- security ideas allowed.

## 1. What the four angles agree on

### Making things is now cheap. Proving they're safe is not.
AI has made it cheap to produce code, pull requests, agents, MCP servers and AI features. What is now scarce is **proof and control**: showing that what the AI built or did is safe, correct and allowed. All four angles reached this conclusion separately:
- **Coding agents:** pull requests merged per developer roughly doubled while review time rose about 90%, per Faros on about 10,000 developers (Jun 2025). DORA 2025 still links AI use to delivery instability.
- **Companies adopting AI:** only 37% report any EBIT impact (McKinsey 2026). The main reasons cited are weak risk controls, data that isn't ready, and integration (Gartner, RSM, MIT NANDA).
- **Buyers:** a vendor can hold a clean SOC 2 report without a single tested AI control (CSA, Aug 2026). Buyers have responded by adding AI security questionnaires to every deal.
- **Infrastructure:** the MCP registry grew from about 2k servers to about 65k in a year. The July 2026 MCP spec overhaul forces every server to migrate by July 2027 or later.

### Large buyers have already bought the broad platforms
About 30 AI and agent security startups have been acquired since 2024. The horizontal categories are gone:
- **Prompt firewalls:** Lakera, Protect AI, Prompt Security, CalypsoAI
- **Agent identity:** CyberArk, SGNL, Veza, Astrix, Oasis
- **AI gateways:** Portkey, Natoma
- **Observability and evals:** Langfuse, Helicone, Arize, Galileo, Promptfoo

What is left for a small team:
- **mid-market buyers** that enterprise sales teams skip;
- **a single technology stack or industry**;
- **technical evidence that requires connectors**, which a checklist product can't produce.

### Avoid
- General-purpose AI code review: CodeRabbit is valued at $1.5B, Cursor bought Graphite, and Claude Code Review exists.
- LLM observability and evals.
- Generic MCP or AI gateways, which are now free from Microsoft, Docker, Kong and IBM.
- Agent identity issuance, which Entra and Okta now bundle.
- AI receptionists and AI sales reps.
- AI bookkeeping software, where Basis is valued at $1.15B.
- Visibility in AI search results (GEO), with 50+ funded companies.
- Agent payments.
- Products built around a compliance deadline. The EU AI Act high-risk rules slipped to 2027–28, Colorado's AI law was replaced, and CMMC Phase II was suspended.

## 2. Ranked opportunities

| # | Opportunity | Main buyer | Fit | Confidence |
|---|---|---|---|---|
| 1 | **AI trust evidence engine for B2B SaaS vendors** (includes MCP server security and conformance testing) | Security and compliance lead at a 20–300 person SaaS company shipping AI features | Excellent | Medium |
| 2 | Same evidence engine sold through **MSPs** (cyber-insurance and compliance packages for small businesses) | MSP owner | Excellent | Medium |
| 3 | **Guardrails and rehearsal for AI-written Postgres changes** (QueryDiff, repositioned) | Platform team at a Series B–D SaaS company | Excellent | Medium-low |
| 4 | **Governance for coding-agent fleets** (Claude Code, Cursor and Codex policy, MCP allowlists, audit) | Engineering manager at a company with 50–500 developers | High | Medium-low |
| 5 | AI cost per customer, per feature and per margin, for SaaS companies reselling AI | CFO or head of product | Good | Medium-low |
| 6 | Local: residential permit preparation in Puget Sound, or record cleanup before small-business sales | Contractors, business brokers | Good | Medium (revenue), low (scale) |

## 3. Top pick: the AI trust evidence engine

**One line:** it connects to a SaaS company's real AI stack (code, LLM gateway, cloud, MCP servers, evals) and produces the proof its customers' security teams demand.

**What the evidence covers:**
- model and subprocessor inventory;
- data-flow maps;
- whether customer data is used for training;
- MCP server security and spec-conformance results;
- red-team and eval results;
- answers mapped to CSA AICM and ISO 42001, kept continuously up to date.

**Why it's the best fit:**
- **Buyers create the demand, not regulators.** Every enterprise deal now includes an AI review. That demand survives regulatory delays, which have already killed three deadline-driven categories.
- **The moat is real technical evidence, not text.** LLMs can write questionnaire answers, so answer-writing tools (Conveyor, Loopio, SafeBase) are crowded. The defensible piece is connectors that make each answer *true and verifiable*.
- **It fits the founder closely:** security, connectors, RAG, and experience as an engineering manager on the buying side.
- **Calm economics:** about 200 customers at $1–1.5k/month gives $2.4–3.6M ARR. Auditors, vCISOs and Vanta/Drata integrations act as partners rather than rivals.
- **It can grow into more products from one core:**
  1. Free open-source MCP security and conformance CLI, plus a GitHub Action, as the developer funnel.
  2. A hosted "AI trust report" badge.
  3. Continuous AI evidence monitoring.
  4. The same engine sold through MSPs (opportunity #2).
- **AI-heavy by nature:** an LLM maps evidence to controls and drafts answers. Deterministic connectors keep the answers honest.

**Risks:**
- Vanta, Drata (which owns SafeBase) or Snyk (which bought Invariant's mcp-scan) could build this in.
- Security buyers want a vendor they can trust.
- AICM and ISO 42001 are still niche, with roughly 350–500 ISO 42001 certificates worldwide.

**How to start:** integrate with Vanta and Drata instead of competing with them. Lead with the MCP angle because it's specific, timely and developer-friendly.

## 4. Validation plan (about 4 weeks, ~10 h/week)

1. **Weeks 1–2: build the free tool.** Ship an open-source MCP server security and conformance scanner covering:
   - tool poisoning and over-broad scopes;
   - token passthrough;
   - the 2026 auth changes (CIMD instead of Dynamic Client Registration).

   Run it on the top ~50 open-source MCP servers on your own machine and publish aggregate findings. Disclose any vulnerabilities responsibly. This tests developer pull and builds credibility.
2. **Weeks 1–4, in parallel: interview buyers.** Talk to 15 security and compliance leads at Series A–C SaaS companies. Ask:
   - how many AI questionnaires they handled last quarter;
   - how many hours each took;
   - what they would pay to cut that time to minutes with evidence attached.
3. **Kill criteria:**
   - fewer than 5 of the 15 handle at least 3 AI reviews a quarter; or
   - nobody will pre-pay or sign a letter of intent for a $500+/month pilot; or
   - the scanner gets fewer than 200 GitHub stars or installs in its first month.

   If it fails, fall back to #3 (Postgres) or #4 (coding-agent governance). Each reuses part of the work.
