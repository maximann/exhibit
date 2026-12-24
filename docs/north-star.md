# Exhibit: north star (v1, 2026-12-23)

> We work backward: imagine the sales call, then build the product that makes it true. v0 produced three candidate sales calls (`decks/`). Each went to a simulated skeptical buyer (`docs/reviews/`). This v1 records what we learned and the direction we're committing to first. Expect it to change once real buyers talk to us.

## One line
**Exhibit keeps your security promises true as your systems change, and proves it.**

Every software company now makes promises about its AI and its security:
- answers in security questionnaires;
- statements on cyber-insurance applications;
- claims about its MCP server or agent integration.

Those promises are written once, by hand, and then the systems change underneath them. Exhibit turns each promise into a check:
- it runs the checks continuously, in your environment;
- it flags the change that breaks a promise, where the work happens (the PR, the ticket);
- it keeps a dated, reproducible evidence trail you can show anyone.

## What the buyer panel taught us
All three simulated buyers scored their deck **4/10**. They agreed on what was wrong and what was worth paying for.

**What made them lean in.** In every case it was a change caught at the moment it happened:
- **A, security lead: drift.** A new model provider merged, and the answers it affects are flagged.
- **B, MCP publisher: the PR check.** An over-broad scope is caught on the PR that introduced it, with a suggested fix.
- **C, MSP owner: dated snapshots.** "What did MFA look like the day you signed the insurance form?"

**What left them cold.** Anything that was another destination: the trust room, the badge in a README, the enterprise allowlist, the QBR pack.

**The objections all three raised:**
1. **Overclaiming.** Evidence of a setting is not proof of a promise. "ZDR is on" does not prove "never trains on customer data". "21 of 22 users have MFA" means **No** on a yes/no form. One confident wrong answer makes us a liability.
2. **Trusting a tiny vendor with broad access.** Source code, cloud accounts, 70 client tenants. This is the biggest structural objection for a bootstrapped company.
3. **"One more console" and overlap.** Vanta, Snyk, Lighthouse and ScalePad already exist. We have to land in the tools people already use.
4. **Honesty.** Say solo founder, say what's live, and avoid absolutes. A "small team" claim that later proves untrue ends the relationship.

## Product principles (v1)
1. **Calibrated claims, not green checkmarks.** Every promise is rated **Proven**, **Partially supported**, **Contradicted** or **Unknown**, and each rating states exactly what the evidence covers and what it doesn't. The product must never make a material claim it can't support. This is the brand.
2. **Runs in your environment; open-source collectors.** The scanner and evidence collectors are open source and run in the customer's CI or on their machine. A reviewer can re-run them and get the same signed result: reproducibility beats a logo. Nothing leaves unless the customer chooses to share it. This answers the vendor-trust objection for a tiny company.
3. **Catch the change where the work happens.** GitHub checks, SARIF, PSA tickets, Slack. No new console is required to get value.
4. **Promises are the core object.** Import the answers you've already given (questionnaires, insurance forms, MCP claims), map each to checks, and keep them true.
5. **Integrate, don't replace.** Export to Vanta and Drata, the trust center, and the customer's own workflow.
6. **Honest company.** One founder, stated up front. Our own security package is published as exhibits. There's a bus-factor plan: open source plus a full export.

## Build order (first north star)
| Step | What | Why first |
|---|---|---|
| **1. Open-source `exhibit` CLI + GitHub Action** | Evidence collectors and checks that run locally or in CI and emit signed JSON, SARIF and Markdown. First check packs: **MCP server security and conformance** (call B) and **AI-stack inventory** from a repo (call A). | Free adoption came out at about 8/10. It's cheap to build, fun, developer-led, and becomes the engine everything else runs on. |
| **2. Promises** | A `promises.yaml` (later imported from questionnaires) that maps each promise to checks and returns calibrated ratings. Drift alerts on PRs. | This is the drift hook from call A and the core of a recurring subscription. |
| **3. Paid: hosted history and sharing** | A dated evidence archive, answer drafts that cite evidence, export to Vanta and Drata, team workflow. Pricing is reworked: buyers balked at $1,250/mo for two AI features. | Turns step 2 into recurring revenue. |
| Later | MSP channel (call C), questionnaire autopilot, enterprise allowlist | Call C needs a heavy set of integrations (GDAP, ConnectWise, NinjaOne, carrier forms) and carries liability risk. Revisit once the engine works. |

## Prototype v0 (what we build next)
- **`exhibit scan mcp <url | command>`**: checks auth conformance (CIMD, no DCR-only), scopes against declared usage, poisoning patterns in tool descriptions, description changes against a baseline, and transport conformance.
- **`exhibit inventory <repo>`**: static discovery of AI providers, models, SDKs and MCP servers in code and config, each with file and line evidence.
- **`exhibit check promises.yaml`**: evaluates promises against collected evidence. Each result is Proven, Partial, Contradicted or Unknown, with its scope stated.
- **Outputs:** signed JSON, SARIF and Markdown, plus a GitHub Action that comments on PRs when a promise's status changes.

## What must be true (test with real buyers)
1. Security leads and MCP publishers will run an open-source collector, and their buyers' reviewers will accept a reproducible signed report, or at least engage with it.
2. Calibrated ratings ("Partially supported: covers OpenAI and Bedrock, not your fine-tuning pipeline") are trusted more than a confident "Yes".
3. Drift on promises is painful enough to pay for monthly, not just once a year.
4. At least 5 of 15 interviewees would pre-pay or sign a letter of intent for a paid pilot.

## The company (unchanged)
- Calm and bootstrapped. The target is about $1.5–3M ARR, enough to support a small team of friends long term, and it should stay fun.
- Solo and part time to start. Small and AI-heavy. Customer-funded.
