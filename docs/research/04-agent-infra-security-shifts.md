# Research: agent infra security shifts

_Research agent report, 2026-12-23._

**Agent platform, infra and security: ranked opportunities for a bootstrapped founder (as of 2026-12-23)**

**Summary.** Large buyers have already bought the broad AI-security platforms: prompt firewalls, AI-SPM, enterprise agent identity, AI gateways and LLM observability. A good secondary tracker that cites SEC filings lists about 30 acquisitions in AI and agent security since 2024 ([guptadeepak tracker](https://guptadeepak.com/agent-security/deals/), [Security Boulevard, Dec 2026](https://securityboulevard.com/2026/12/ai-agents-in-2026-15-deals-a-new-mcp-and-what-broke/)). The openings left for a small team are narrow, technical and either tied to one stack or aimed at the mid-market. The big vendors' enterprise sales motion doesn't reach those buyers.

**What has been bought (prices from SEC filings unless marked "reported")**
- **AI firewalls and AI-SPM:**
  - Protect AI → Palo Alto Networks, $634.5M
  - Lakera → Check Point, $201.8M
  - Prompt Security → SentinelOne, $160.2M
  - CalypsoAI → F5, $145.2M
  - Pangea → CrowdStrike, $222.7M
  - Aim → Cato Networks
  - SPLX → Zscaler
  - Acuvity → Proofpoint
  - Virtue AI → Fortinet
  - Zenity → F5, about $700M, pending ([GeekWire](https://www.geekwire.com/2026/seattles-f5-to-buy-ai-agent-security-startup-zenity-for-700m-as-it-raises-revenue-outlook/))
- **Non-human and agent identity:**
  - CyberArk → Palo Alto Networks, $21.1B
  - SGNL → CrowdStrike, $637M
  - Veza → ServiceNow, $1.2B
  - Astrix → Cisco, about $400M reported
  - Oasis → Cyera, $1B reported
  - Entro → SailPoint, $122.6M
  - Permiso → Okta
  - Stytch → Twilio
- **Gateways and MCP:**
  - Portkey → Palo Alto Networks, $117M ([PANW](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents))
  - Natoma → Snowflake, $128M
  - Smithery → Arcade
- **Observability and evals:**
  - Langfuse → ClickHouse (Jan 2026)
  - Helicone → Mintlify (Mar 2026, now in maintenance mode)
  - Galileo → Cisco (2026)
  - Arize → Dynatrace, $915M ([Dynatrace, Aug 2026](https://www.dynatrace.com/news/press-release/dynatrace-to-acquire-arize/))
  - Promptfoo → OpenAI ([Promptfoo, Mar 2026](https://www.promptfoo.dev/blog/promptfoo-joining-openai/)) ([consolidation map](https://llmtools.cc/blog/llm-observability-acquisitions-2026/))
- **Agent integrations:** Pipedream → Workday, about $111M ([SiliconANGLE](https://siliconangle.com/2025/11/19/workday-acquire-pipedream-extend-ai-agent-integrations-across-enterprise-apps/), [Dealroom](https://app.dealroom.co/news/note/pipedream-workday-111m-sec-other-acquisitions-dec-2025)).
- **Funding rounds:** Arcade $60M Series A (Jun 2026) ([Arcade](https://www.arcade.dev/blog/arcade-series-a/)), Composio $25M (Jul 2025) ([SiliconANGLE](https://siliconangle.com/2025/07/22/composio-raises-25m-funding-ease-ai-agent-development/)), Nango $7.5M seed (Apr 2026) ([Nango](https://nango.dev/blog/nango-raises-7-5m-led-by-gradient)).
- **Scale of consolidation:** CrowdStrike agreed to buy Zscaler for $43.9B (Nov 23, 2026) ([CSO Online](https://www.csoonline.com/article/4252013/crowdstrike-buys-missing-network-piece-in-43-9b-zscaler-deal.html)).

---

## Ranked theses

### 1. MCP server security and spec-conformance testing in CI, plus a trust report for teams that publish MCP servers
- **Need:** Every SaaS vendor now ships an MCP server, and enterprise buyers ask whether it is safe. Builders need to test for tool poisoning, over-broad scopes and token passthrough, and to keep up with spec changes.
- **Evidence:**
  - The MCP registry listed about 64.9k servers in Nov 2026, up from about 2k a year earlier.
  - Monthly downloads of the TypeScript SDK went from 35M to 296M.
  - The July 2026 spec revision made MCP stateless and deprecated Dynamic Client Registration in favour of Client ID Metadata Documents. Enterprise-Managed Authorization became stable in November ([Security Boulevard](https://securityboulevard.com/2026/12/ai-agents-in-2026-15-deals-a-new-mcp-and-what-broke/)).
- **Why now:** The twelve-month deprecation window, which runs to at least July 2027, forces every server to migrate.
- **Crowd:** Invariant (mcp-scan) went to Snyk and Promptfoo went to OpenAI. The remaining neutral open-source tooling looks thin and unowned.
- **Gap:** An open-source CLI or GitHub Action that runs conformance, auth and poisoning tests, with a paid hosted badge or report that vendors attach to security questionnaires.
- **Path to $2–3M ARR:** About 300–600 vendors paying $3–8k a year, plus some enterprise "registry vetting" deals.
- **Founder fit:** Very high. It combines connectors, auth and security.
- **Confidence:** Medium. Snyk or GitHub could bundle this.

### 2. Governance for coding-agent fleets (Claude Code, Cursor, Codex, Copilot) at 50–500-developer companies
- **Need:** Central control of MCP allowlists, skills and plugins, managed settings, egress sandboxing and audit trails.
- **Evidence:**
  - Cursor's own documentation says its per-user MCP allowlists are not a security boundary. GitHub calls server names "a convenience, not a security control" ([Permit.io comparison](https://www.permit.io/blog/coding-agent-security-controls-compared), [Codacy](https://blog.codacy.com/who-approves-the-skills-plugins-and-mcp-servers-your-coding-agents-load)).
  - Supply-chain incidents: a poisoned LiteLLM release (Mar 2026) and malicious Microsoft Agent Framework releases (Nov 2026).
  - Palo Alto Networks bought Koi, about $231M by SEC filing, to secure the "agentic endpoint" ([PANW](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint)).
- **Gap:** One cross-vendor policy file, drift detection and audit export, sold self-serve to engineering managers rather than CISOs.
- **Path:** Charge $5–15 per developer per month. About 1,500 companies averaging 100 developers would be roughly $2–3M ARR.
- **Fit:** High. The founder has been an engineering manager and is the buyer persona.
- **Confidence:** Medium. The agent vendors' own admin consoles are the main threat, so the product must stay cross-vendor.

### 3. Agent and OAuth-grant inventory with least-privilege cleanup for the mid-market (non-human identity "lite")
- **Need:** Find every AI app, agent, MCP connection and OAuth grant in Google Workspace, M365, Slack, GitHub and Salesforce, then revoke or right-size it.
- **Evidence:**
  - Freshworks surveyed 1,000 mid-market IT leaders. Over 90% claimed full visibility into AI tools, yet 71% admitted unseen unsanctioned use ([Freshworks](https://www.freshworks.com/theworks/employee-experience/shadow-ai-governance/)).
  - RSM found only 27% of middle-market firms have a governance model covering all production AI use cases ([RSM](https://www.rsmus.com/middle-market/cybersecurity-mmbi/artificial-intelligence)).
- **Crowd:** Astrix, Oasis, Entro, SGNL and Veza were all acquired at enterprise price points, which leaves companies of 200–2,000 employees underserved.
- **Gap:** Self-serve setup in about 10 minutes, priced around $500–2k a month, with an MSP channel.
- **Fit:** High.
- **Confidence:** Medium-low. Microsoft Entra Agent ID went GA in April 2026 and Okta Agent SSO is bundled free in core SSO ([comparison](https://www.beri.net/article/okta-vs-entra-agent-id-vs-sailpoint-agent-identity-2026)). Any product here must be cross-IdP and focused on cleanup.

### 4. Vertical connector and MCP layer for security tools, sold to AI-SOC startups and MSSPs
- **Need:** Reliable, well-scoped, tested connectors to EDR, SIEM, IdP and ticketing APIs, with rate limits, pagination and normalized schemas. This is unglamorous work that agent builders keep redoing.
- **Crowd:** Horizontal players are well funded (Composio, Arcade, Nango, Merge). None is focused deeply on security tools.
- **Path:** Open-source connectors, with paid hosting, SLAs and a maintained schema. Charge $1–5k a month to about 60–100 customers.
- **Fit:** Highest. This is the founder's current job.
- **Confidence:** Medium. It is a small buyer pool, and the founder must check their current employment agreement's IP and non-compete terms first.

### 5. Turning AI-usage logs into compliance evidence (ISO 42001 / EU AI Act)
- **Need:** Read gateway, MCP and agent logs and map them to control evidence, then push it into Vanta or Drata.
- **Evidence:**
  - The EU AI Act's broad obligations applied from Aug 2, 2026. Vanta counts 150+ controls for it ([Vanta](https://www.vanta.com/products/eu-ai-act)).
  - Drata's agent-governance product is still in early access ([Drata](https://drata.com/learn/agent-gov/ai-agent-governance-software)).
- **Gap:** An integrator that turns logs into evidence, distributed as an app in those platforms' integration marketplaces.
- **Confidence:** Low-medium. Vanta and Drata may build this themselves.

### 6. Per-tenant AI cost and margin attribution for B2B SaaS companies that resell AI
- **Evidence:** The State of FinOps 2026 survey (secondary citation) says 98% of respondents now manage AI spend, up from 31%, and that AI cost management is the top skills gap ([finops.org working group](https://www.finops.org/wg/token-economics-saas/), [summary](https://www.ajayk.sh/blog/finops-for-ai-token-costs-focus-2026/)).
- **Gap:** Gateways and observability tools capture token counts. Few tools reconcile token cost against each customer's plan, gross margin and price changes.
- **Fit:** Moderate. This is MBA plus infrastructure work rather than security.
- **Confidence:** Low-medium. Billing platforms (Stripe, Metronome, Orb) and Vantage can absorb it.

### 7. Permission-aware RAG ingestion for regulated mid-market firms, self-hosted
- **Need:** Sync document ACLs into the retrieval layer so the agent never returns what the user can't see.
- **Crowd:** Parsing is crowded (Unstructured, LlamaParse, Reducto) ([HF timeline](https://huggingface.co/blog/nchhaya/enterprise-document-ai-timeline-2026)). Demand data for on-prem AI in this segment is weak and mostly comes from vendors.
- **Confidence:** Low. A services trap is likely.

---

## Traps
- **Prompt-injection firewalls and AI-SPM.** These are now features of SASE, EDR and data-security suites (10+ acquisitions). Platform vendors give them away.
- **LLM observability and evals.** Four of the leaders were acquired in 2026. Open-source Langfuse and Phoenix remain free, so a new entrant competes with free software backed by a buyer's balance sheet.
- **Generic MCP or AI gateways.** There are free options from Microsoft (1.0 in Oct 2026), Red Hat, IBM ContextForge, Docker, Kong and Obot ([Lunar](https://www.lunar.dev/post/the-best-open-source-mcp-gateways-in-2026)).
- **Agent identity issuance.** Entra and Okta bundle it, and Okta's Cross App Access became the MCP Enterprise-Managed Authorization extension ([StartWithIdentity](https://startwithidentity.com/blog/agent-identity-gets-a-protocol/)).
- **Horizontal unified APIs.** Too many well-funded players, and Workday is consolidating Pipedream's automation side: Pipedream Workflows is in maintenance mode and shuts down in March 2027.
- **Agent payments.** x402 settled about $24M over 30 days at roughly $0.32 per payment, per one dashboard reading (secondary) ([agentlux](https://agentlux.ai/blog/the-agent-payments-showdown-x402-vs-ap2-vs-mpp-vs-acp-in-2026)). Stripe, Google, Coinbase and Visa own the protocols, so volume is low and the economics flow to them.
- **Model-lab absorption.** OpenAI bought Promptfoo, and the agent vendors are shipping their own admin consoles. Anything that only one model vendor's customers need is at risk.

**Caveats.**
- The deal list relies on secondary trackers. They cite SEC filings, but I checked primary sources only for CrowdStrike–Zscaler, Arize and Portkey.
- I did not verify the ServiceNow–Traceloop deal, so it is left out of the list above.
- The market-size figures in the paths to $2–3M ARR are my estimates, not sourced data.

**My recommendation:** combine #1 and #4. Release open-source MCP and connector security tooling that serves the security-tool ecosystem the founder already knows. #2 is a strong alternative with a faster self-serve motion.