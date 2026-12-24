# Exhibit: north star (draft v0, 2026-12-23)

> This is a working-backward document. We imagine the sales call first: company background, pitch, demo. Then we build the product that makes the call true. Things will change as we learn. This document records the current best guess.

## One line
**Exhibit turns what your AI systems actually do into evidence your customers' security teams accept.**

The longer form: AI made building software cheap. Proving it is safe did not get cheaper, and that proof is now the bottleneck in every deal. Exhibit is the evidence layer for the AI era. It covers anything an AI system does or touches, and proves it to the people who need to trust it.

## The company we want to be
- **Calm and bootstrapped.** Funded by customers, not VCs. We grow slowly and sustainably, aiming for about $1.5–3M ARR. That supports a small team of friends for the long term. We want it to stay fun.
- **AI-heavy and small.** A few excellent engineers with heavy AI leverage, targeting $300–500k of revenue per person.
- **Starts with one person, part time.** Friends join only if they also want to do it outside their day jobs, until revenue says otherwise.
- **Sales asset:** "We'll be here in 10 years, and nobody is pushing us to upsell you." Security buyers value vendor stability.

## Operating principles (also product principles)
1. **Evidence, not claims.** Every statement we generate links to a verifiable artifact, such as a config, a commit, a test run or an API response. If we can't prove it, we say so.
2. **Read-only by default.** We never need write access to a customer's systems.
3. **Least data.** We store metadata and evidence snapshots, not customer content. Self-hosted collectors come later, for strict buyers.
4. **Integrate, don't replace.** Vanta, Drata, trust centers and GRC tools are channels, not enemies.
5. **Deterministic first, LLM second.** Connectors and tests establish facts. LLMs map those facts to questions and draft the prose. A human approves anything that is sent out.

## Three candidate sales calls (pitch + demo variants)
The company background is shared. The product pitch and demo differ:

| Call | Buyer | Pain | Product in the demo | Price hypothesis |
|---|---|---|---|---|
| **A. AI trust evidence** | Head of security or compliance at a 20–300 person B2B SaaS company shipping AI features | Every enterprise deal now includes an AI security review. Answers are hand-written claims, engineers get pulled in, and deals stall for weeks. SOC 2 doesn't cover AI. | Connect read-only, then: an AI system inventory, questionnaire answers each backed by an exhibit, drift alerts, and a buyer-facing trust room | $1,250/mo Growth; $15k/yr pilot-to-annual |
| **B. MCP server trust** | Engineering or product leader at a SaaS company publishing an MCP server or agent integration. Secondary buyer: the enterprise security team vetting servers. | Enterprises block unvetted MCP servers. The 2026 spec changed auth. Tool poisoning and over-broad scopes are now standard questions. | An open-source scanner in CI, PR findings, a hosted Verified report with a badge, and an enterprise allowlist view | Free open-source tool; $299/mo per verified server; enterprise registry later |
| **C. MSP evidence packages** | Owner or vCISO at a managed IT provider (MSP) with 20–200 small-business clients | Cyber-insurance renewals and compliance paperwork are eating technician hours, and clients are adopting Copilot and ChatGPT with no oversight. MSPs aren't making money from AI. | A multi-tenant dashboard, per-client evidence packages, a pre-filled insurance application, an AI-exposure report, and a quarterly business review export | $79 per client per month wholesale; the MSP resells at $200+ |

**Current hypothesis:**
- **A** is the core business.
- **B** is the developer-led funnel. It brings credibility, open-source distribution and a timely hook.
- **C** reuses the same evidence engine through a channel.

The decks test which story lands hardest in real conversations.

## What must be true (test these)
1. Security and compliance leads at Series A–C SaaS companies handle at least 3 AI reviews a quarter and spend at least 5 hours on each.
2. They trust machine-collected evidence more than hand-written answers, and so do their buyers.
3. Read-only connectors to GitHub, a cloud account and the LLM providers are enough to answer at least 60% of a typical AI questionnaire with evidence.
4. At least 5 of 15 interviewees would pre-pay or sign a letter of intent for a pilot of $500/mo or more.

## Artifacts
- Research: `docs/research/`. Earlier rounds: `docs/history/`.
- Pitch decks: `decks/` (sources), published as Slides artifacts (links in `decks/README.md`).
