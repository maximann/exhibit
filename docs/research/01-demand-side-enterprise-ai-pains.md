# Research: demand side enterprise ai pains

_Research agent report, 2026-12-23._

**Demand-side research: AI adoption pain points and gaps for a 1–5 person bootstrapped team (as of Dec 23, 2026)**

**The demand picture.** Spending is clearly not the constraint:
- Menlo Ventures estimates enterprise AI spend at about $177B by September 2026, up 5.4x in a year. Buyers spent about 2.5x what they had budgeted ([Menlo, Nov 3 2026](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf)). Menlo invests in Anthropic, so read this as one investor's estimate.

Turning that spend into results is the problem:
- Only 37% of McKinsey respondents report any EBIT impact, the same share as last year. About 20% say AI operating costs have limited their use. Large companies scaling agents rose from 27% to 40% ([McKinsey State of AI 2026, Aug 2026](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai)).
- MIT NANDA's "95% of pilots fail" figure blames a "learning gap" and poor integration, not model quality. It also reports that bought tools succeed about 67% of the time, against roughly a third of that for internal builds ([Fortune, Aug 2025](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/)). The method is thin, so treat the 95% as a headline, not a measurement.
- Gartner forecasts:
  - more than 40% of agentic projects canceled by 2027 because of cost, unclear value and weak risk controls ([Jun 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027));
  - 60% of AI projects without AI-ready data abandoned through 2026 ([Feb 2025](https://www.gartner.com/en/newsroom/press-releases/2025-02-26-lack-of-ai-ready-data-puts-ai-projects-at-risk)).
- Mid-market firms (RSM survey, n=1,030, March 2026): 86% say AI is "integrated" but only 36% have it fully embedded in core processes. The top barriers are data quality, governance and integration ([RSM 2026](https://rsmus.com/insights/services/digital-transformation/rsm-middle-market-ai-survey)).

---

## Ranked opportunities

### 1. Evidence of AI controls for B2B SaaS companies that sell AI features
- **Need:** Buyers now send AI questionnaires and AI addendums on top of SOC 2. They ask:
  - whether the vendor trains on customer data;
  - which model providers sit underneath;
  - whether there are evals, drift monitoring and logs of what agents did.
- **Evidence:** The Cloud Security Alliance notes that a vendor can hold a clean SOC 2 Type II with "zero tested controls" over AI, and the AICPA has published no AI-specific criteria ([CSA, Aug 30 2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-soc2-ai-controls-gap-20260830-csa-styled/)). CSA's AI Controls Matrix (AICM) v1.1 maps to ISO 42001, NIST AI RMF and the EU AI Act. ISO 42001 is still small: roughly 350–500 certifications worldwide, and that count is rough ([BSI's 50th certificate, Nov 2026](https://www.bsigroup.com/en-US/insights-and-media/media-center/press-releases/2026/november/bsi-awards-its-50th-iso-iec-42001-certificate/)).
- **Why now:** Every SaaS company is shipping AI features, so every deal now has an AI security review.
- **Crowding:** Vanta and Drata offer AI assessments, and Drata bought SafeBase. Conveyor ($19M raised) automates questionnaire answers. These platforms collect checkbox evidence. They do not generate AI-specific technical evidence.
- **Gap:** Connect to the vendor's code, LLM gateway and cloud. Automatically produce:
  - a model and subprocessor inventory;
  - data-flow diagrams;
  - eval and red-team results;
  - answers mapped to AICM and ISO 42001.
  Integrate with Vanta and Drata instead of competing with them. Customers would be 20–300 person AI-feature companies.
- **Path to $2–3M ARR:** About 200 customers at $1–1.5k/month. Partner with auditors and vCISOs.
- **Fit:** Excellent. Security background, connectors, RAG.
- **Confidence:** Medium-high.

### 2. AI cost and unit economics for SaaS companies shipping AI features
- **Evidence:**
  - IDC, via Flexera: 90% of organizations exceeded their token budgets in 2026, and 54% review AI cost only quarterly or less often.
  - 98% of FinOps teams now manage AI spend ([CIO Dive](https://www.ciodive.com/news/how-ai-cost-management-shaped-finops-2026/886228/); [Flexera](https://www.flexera.com/blog/ai/the-ai-cost-reckoning-why-token-bills-are-becoming-the-new-cloud-bill/)).
  - McKinsey: AI cost depends on routing and agent behavior, and overruns show up only after the money is spent ([McKinsey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-cost-of-intelligence-how-cios-can-manage-ai-demand-at-scale)).
- **Crowding:** Vantage, CloudZero, Harness and Flexera cover cloud FinOps. LiteLLM and OpenRouter are model routers. Helicone was acquired by Mintlify (Mar 2026).
- **Gap:** Cost-to-serve per customer, feature and agent run, joined to Stripe revenue, for $5–100M ARR SaaS companies. It answers "which customers are unprofitable since we added AI?" and should feed pricing decisions. FinOps tools come from the infrastructure side; this would serve finance and product leaders.
- **Path:** $500–2k/month × 150–250 customers.
- **Fit:** Strong. Distributed-systems background plus the MBA.
- **Confidence:** Medium. The risk is that observability vendors add this as a feature.

### 3. Permission and data-oversharing readiness for Copilot, Glean and agents in the mid-market, sold through MSPs
- **Evidence:**
  - CoreView: about two-thirds of organizations delayed or canceled Copilot over data exposure ([CoreView](https://www.coreview.com/news/66-percent-of-enterprises-delay-microsoft-copilot)).
  - ShareGate (n=851, Mar 2026): 93% were confident in their governance, yet 29% had already seen AI surface data it shouldn't have ([ShareGate](https://sharegate.com/blog/93-of-it-leaders-are-confident-in-their-ai-governance-but-nearly-1-in-3-report-data-exposure-incidents)).
  - Only 10% of MSPs say most of the client tenants they manage are ready ([WindowsForum](https://windowsforum.com/windows-news.4/msp-copilot-readiness-lags-behind-governance-demand.443881/)).
  - These are all vendor surveys.
- **Crowding:** Microsoft now includes SharePoint Advanced Management with Copilot licenses ([MS Learn](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-blueprint-oversharing)). Varonis, AvePoint, Syskit and CoreView also sell here.
- **Gap:** A multi-tenant tool for MSPs that covers Google Workspace, Slack, Box and agent connectors, not just Microsoft 365. It would show what each agent can reach and fix it.
- **Path:** Charge per tenant, e.g. $50–150/tenant/month × 2,000 tenants.
- **Confidence:** Medium-low. Microsoft's bundling squeezes the M365-only part.

### 4. Productized back-office agents for one mid-market vertical
Candidates include freight brokerage, specialty insurance MGAs and multi-location dental practices.
- **Evidence:**
  - MIT: back-office automation shows the best ROI, and buying beats building.
  - RSM and Klarus: integration and lack of expertise stall pilots ([Klarus, Jul 2026](https://www.businesswire.com/news/home/20260708556316/en/)).
  - Smaller organizations scaling agents are flat at 22% (McKinsey 2026).
- **Crowding:** Heavy funding goes to horizontal agent platforms. Coverage of specific verticals is patchy, and I did not verify it vertical by vertical.
- **Gap:** A connector into a legacy system of record (an industry ERP or TMS), plus one workflow such as document intake or reconciliation, plus evals. Sell on outcomes.
- **Path:** 40–60 customers × $3–5k/month.
- **Fit:** Good technically. Needs real domain access.
- **Confidence:** Medium. Pick a vertical where you already know someone.

### 5. Agent-ready connectors for long-tail systems of record (MCP servers that respect access controls)
- **Evidence:** Integration is a top scaling barrier (RSM, MIT). Workday bought Pipedream to supply connectors for its agents ([Workday, Nov 2025](https://newsroom.workday.com/2025-11-19-Workday-Signs-Definitive-Agreement-to-Acquire-Pipedream)).
- **Crowding:**
  - Merge and Composio sell agent connectors.
  - Obot ($35M seed) and Runlayer ($11M) sell MCP gateways ([TechCrunch](https://techcrunch.com/2025/11/17/mcp-ai-agent-security-startup-runlayer-launches-with-8-unicorns-11m-from-khoslas-keith-rabois-and-felicis)).
  - Manufact raised $6.3M for MCP developer infrastructure ([SiliconANGLE](https://siliconangle.com/2026/02/12/manufact-raises-6-3m-help-developers-connect-ai-agents-model-context-protocol/)).
- **Gap:** Systems these vendors skip: on-prem or vertical ERPs, AS/400 systems, industry portals. Sell hardened MCP servers with permission-aware sync and audit logs, licensed per system.
- **Fit:** Highest on skills.
- **Confidence:** Medium-low. Unified-API players can add the long tail over time, and each connector market is small.

### 6. Eval and regression packs for agents in one regulated domain
- **Evidence:** Gartner lists "inadequate risk controls" among the main reasons projects get canceled. Its 2026 research says agent adoption is outpacing governance ([Gartner](https://www.gartner.com/en/articles/agentic-ai-oversight)).
- **Crowding:** Severe.
  - Braintrust raised $80M at an $800M valuation ([SiliconANGLE, Feb 2026](https://siliconangle.com/2026/02/17/braintrust-breaks-80m-series-b-funding-round-become-observability-layer-ai/)).
  - ClickHouse acquired Langfuse.
  - Galileo is being folded into Splunk under Cisco.
  - Dynatrace reportedly agreed to buy Arize for $915M. I did not confirm this.
- **Gap:** Domain test suites and an audit-ready report, e.g. for collections or claims agents. The value is content, not tooling.
- **Confidence:** Low-medium.

### 7. Shadow AI discovery for SMBs through MSPs
- **Evidence:** 49–52% of workers use unapproved AI tools, and 51% have connected AI tools to work systems without IT approval ([CIO.com](https://www.cio.com/article/4124760/roughly-half-of-employees-are-using-unsanctioned-ai-tools-and-enterprise-leaders-are-major-culprits.html); [The Register, May 2026](https://www.theregister.com/ai-ml/2026/05/27/bosses-blinded-by-confidence-about-shadow-ai-use-by-workers/5247275)). These are vendor surveys.
- **Crowding:** Secure access (SSE/CASB) vendors, browser-security vendors, Proofpoint (which bought Acuvity in Feb 2026), and likely more consolidation I haven't verified.
- **Gap:** A cheap MSP tool that reads OAuth grants and connected AI apps.
- **Confidence:** Low. It is turning into a feature of bigger security products.

---

## Hyped but crowded: likely traps
- **Agent identity / non-human identity:**
  - Oak: $60M seed ([Dealroom](https://dealroom.co/news/139124-oak-exits-stealth-with-60m-seed-to-build-identity-layer-for-ai-agents/)).
  - NewCore: $66M seed ([SiliconANGLE](https://siliconangle.com/2026/06/15/newcore-launches-security-first-identities-ai-agents-closing-66m-seed-funding-round/)).
  - Keycard: $38M ([SecurityWeek](https://www.securityweek.com/keycard-emerges-from-stealth-mode-with-38-million-in-funding/)).
  - Cyera reportedly bought Oasis for about $1B ([TNW](https://thenextweb.com/news/cyera-oasis-security-1bn-ai-agent-identity-acquisition)).

  A bootstrapped team can't win this platform fight.
- **Compliance tools built around regulatory deadlines:**
  - The EU AI Act high-risk obligations slipped to Dec 2027 for standalone systems and Aug 2028 for systems embedded in regulated products ([Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement)).
  - Colorado's original AI Act was reportedly repealed and replaced by SB 26-189, and enforcement is stayed pending the xAI lawsuit ([Chambers 2026](https://chambers.com/practice-guides/guides/artificial-intelligence-2026/usa-colorado/trends-and-developments); [Jones Walker](https://www.joneswalker.com/en/insights/blogs/ai-law-blog/the-colorado-ai-law-you-prepared-for-is-gone-and-the-rulemaking-comment-window-c.html?id=102o651)). Check the docket before relying on this.

  Demand that depends on a deadline keeps evaporating. Buyer-driven assurance (opportunity #1) is the better version of this idea.
- **Generative engine optimization (getting brands mentioned in AI answers):**
  - Profound reportedly raised $276M across two rounds; that comes from a tracker and is unverified.
  - Peec AI raised $21M ([TechCrunch](https://techcrunch.com/2025/11/17/as-ai-search-upends-brand-discovery-peec-ai-hits-4m-arr-and-raises-21m)).
  - HubSpot bought XFunnel.
  - There are 50+ funded entrants.

  It's a marketing-agency market with a poor fit for this founder.
- **Horizontal LLM observability and MCP gateways:** These are consolidating fast (see #5 and #6).
- **Horizontal enterprise search/RAG and customer-support agents:** Glean, Microsoft Copilot (94% adoption among a16z's surveyed CIOs ([eWeek](https://www.eweek.com/news/enterprise-ai-arms-race/))), Sierra and Decagon. Coding agents are also pushing companies to build their own software rather than buy it (McKinsey 2026).
- **Generic "AI readiness consulting":** Real demand, but it is services work that doesn't scale and fights the Big 4 and RSM.

**Recommendation:** #1 fits best for a calm, bootstrapped company: a security buyer, a technical moat in connectors and evidence, a partner channel, and no deadline risk. #2 is the backup. Before building, validate with 15 interviews with heads of security and compliance at Series A–C SaaS companies.