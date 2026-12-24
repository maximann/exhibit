# Research: services as software smb

_Research agent report, 2026-12-23._

I ranked eight theses for a calm, bootstrapped, AI-heavy company. The bottom line: the big services markets VCs talk about are already crowded with well-funded companies. A 1–5 person team has room in the gaps between legacy systems and in single-region or single-niche work that is too small for those companies. The strongest fits are thesis 1 (IT providers that manage small businesses' systems), thesis 2 (insurance agencies under 10 people) and thesis 4 (cleaning up a retiring owner's books before a sale).

**Why the frame holds.** Bessemer argues that vertical AI competes for *labor* budgets, about 13% of US GDP, not IT budgets at about 1% ([BVP Building Vertical AI, Jan 2026](https://bvp.com/assets/uploads/2026/01/Founders-playbook-for-building-in-Vertical-AI-january-2026-bessemer-venture-partners.pdf)). a16z says the same: AI sells the work itself rather than seats, so it draws on labor budgets ([a16z, Sep 2025](https://a16z.com/ai-will-supercharge-modelbusters/)). That is the pitch, though. Small-business adoption is still low: the Census Bureau's business survey puts AI use at 17–20% of firms for Dec 2025–May 2026 ([Census, May 2026](https://census.gov/library/stories/2026/05/ai-use-businesses.html)). Most small businesses won't buy "AI". They will buy a finished outcome.

---

## Ranked theses

### 1. AI back office for managed IT providers (MSPs): security evidence, compliance paperwork and ticket triage
- **The need:** MSPs are the outsourced IT departments for small businesses. They spend a lot of labor on cyber-insurance questionnaires, Microsoft 365 security reviews, collecting compliance evidence and first-line tickets.
- **Evidence:**
  - Kaseya's 2026 survey: 48% of MSPs say AI and automation is their clients' top IT need, but only 13% earn meaningful revenue from it ([via ITSM.tools](https://itsm.tools/msp-agentic-ai-execution-gap-service-delivery/); Kaseya-sponsored).
  - General Catalyst backed Titan, a company buying MSPs, with $74M. Titan says pilots automated 38% of typical MSP tasks ([PE Wire](https://www.privateequitywire.co.uk/general-catalyst-backs-ai-driven-it-services-platform-titan-with-74m-investment/)).
- **Why now:** Defense-contractor cybersecurity rules (CMMC) Phase 1 has applied since Nov 10, 2025 ([DefenseScoop](https://defensescoop.com/2025/11/10/cmmc-compliance-dod-enforcement-defense-industry-readiness-gaps/)). Only 1% of contractors felt fully prepared ([SecurityWeek](https://www.securityweek.com/cmmc-live-pentagon-demands-verified-cybersecurity-from-contractors/amp/)).
- **Caveat:** Phase II, which would have hit more than 120,000 small contractors, was suspended in July 2026 ([SBA](https://www.sba.gov/article/2026/07/13/sba-commends-us-department-wars-suspension-cmmc-phase-ii-small-defense-contractors/)). Regulation-driven demand can disappear.
- **The crowd:**
  - The big MSP software vendors (Kaseya, ConnectWise, Atera) are adding agents to their platforms.
  - Rewst sells automation to MSPs.
  - Titan is rolling MSPs up.
  - Vanta and Drata cover compliance for startups.
- **The gap:** Connectors that pull evidence from Microsoft 365, the MSP's ticketing and billing system, and security tools, then output a finished cyber-insurance or compliance package. Sell per client to the MSP, which resells it.
- **Path to $2–3M ARR:** About 150 MSPs × 15 end clients × about $100/month comes to roughly $2.7M.
- **Fit:** Excellent. This is the founder's current job (connectors, security, retrieval-based AI), aimed at a channel that buys.
- **Confidence:** Medium-high.

### 2. Workflow layer for small independent insurance agencies
- **The need:** Certificates of insurance, insurer application forms, renewal re-quotes and comparing coverage across policies. Agencies run on old management systems: Applied Epic, AMS360, HawkSoft, EZLynx.
- **Evidence:** VCs are confirming the demand.
  - Outmarket: $17M Series A, then $34.5M Series B, with about 300 agencies including about 25% of the top 100 ([TechCrunch, Sep 2026](https://techcrunch.com/2026/09/28/insuretech-outmarket-raises-34-5m-just-months-after-prior-round/)).
  - Fulcrum: $25M ([Axios, Jan 2026](https://www.axios.com/pro/fintech-deals/2026/01/27/fulcrum-25-million-insurance-automation)).
  - Cara: $8M seed ([FinTech Global, Apr 2026](https://fintech.global/2026/04/01/cara-raises-8m-seed-to-build-ai-platform-for-brokers/)).
  - Harper: AI-native brokerage ([TechCrunch, Feb 2026](https://techcrunch.com/2026/02/25/ai-insurance-brokerage-harper-raises-45m-series-a-and-seed/)).
- **The gap:** Funded players aim at the top 100 agencies. That leaves agencies under 10 people on HawkSoft, EZLynx or QQCatalyst, and specialty lines such as marine, fishing vessels and small commercial in the Pacific Northwest.
- **Path:** About 600 agencies × about $350/month is roughly $2.5M.
- **Fit:** Strong. Integration-heavy, regulated, client-facing.
- **Confidence:** Medium. The window is closing as funded players move down-market.

### 3. Residential permit preparation for one region (WA / Puget Sound)
- **The need:** Contractors building ADUs, remodels, solar and heat pumps lose weeks to incomplete applications and correction cycles that differ by jurisdiction.
- **Evidence:**
  - PermitFlow: $54M Series B ([BuiltIn, Dec 2025](https://builtin.com/articles/ai-construction-platform-permitflow-secures-54m-series-b-20251203)).
  - GreenLite: $49.5M for privatized plan review ([Insight Partners](https://www.insightpartners.com/ideas/greenlite-raises-49-5m-series-b/)).
  - Govstream.ai, in the Seattle area, raised $3.6M selling to cities ([GeekWire, 2025](https://geekwire.com/2025/seattle-area-startup-govstream-ai-raises-3-6m-to-improve-city-permitting-processes-using-ai)).
  - HUD has grants of up to $3M for automated permitting ([Route Fifty, Aug 2026](https://www.route-fifty.com/artificial-intelligence/2026/08/cities-turn-ai-speed-housing-permitting/415564/)).
- **The gap:** Funded players chase commercial projects and big cities. Small residential contractors in Kitsap, Pierce and Snohomish counties are a long tail. A hybrid of AI plus a human expediter, priced per permit, fits.
- **Path:** Realistically $1–2M in one region. $3M needs several states, which means hiring jurisdiction experts.
- **Fit:** Good. Local and physical-business friendly.
- **Confidence:** Medium-low on scale, high on early revenue.

### 4. Cleaning up a retiring owner's books and records before a sale
- **The need:** Nearly half of small-business owners are 55 or older ([U.S. Bank 2025, via Entrepreneur](https://www.entrepreneur.com/business-news/silver-tsunami-coming-for-small-businesses-jobs)). Their books, contracts and customer records are often too messy to survive buyer due diligence or an SBA loan review.
- **Evidence:**
  - The CPA shortage is real and well funded upmarket: Basis is valued at $1.15B ([Accounting Today](https://www.accountingtoday.com/articles/ai-for-accounting-startup-basis-hits-1-15b-valuation)) and Rillet at $1B ([CPA Trendlines, Aug 2026](https://cpatrendlines.com/2026/08/24/rillets-raise-100-million-bets-on-fewer-accountants/)).
  - Exit estimates vary widely between sources, so treat the size loosely ([McKinsey](https://www.mckinsey.com/featured-insights/week-in-charts/boomers-and-the-business-baton)).
- **The gap:** Basis and Rillet sell to accounting firms and mid-market finance teams. Nobody productizes "$5–15k, AI-driven cleanup of 3–5 years of QuickBooks history plus customer-data migration". This is one-off work, so the channel is business brokers, SBA lenders and CPAs.
- **Path:** About 200 engagements at about $12k is $2.4M. Each year starts from zero, so it isn't recurring.
- **Fit:** Strong. MBA, data cleanup, client trust.
- **Confidence:** Medium.

### 5. Back office for small cities and special districts
- **The need:** AI is swelling public-records request volume ([MIT Tech Review, Nov 2026](https://technologyreview.com/2026/11/25/1149702/ai-is-straining-americas-open-records-systems)). Clerks also handle meeting minutes and permit intake.
- **The crowd:** GovAI launched clerical agents ([Smart Cities Dive](https://www.smartcitiesdive.com/news/govai-launches-3-ai-agents-for-local-government-clerical-tasks/876428/)). CivicPlus and other incumbents own the relationships.
- **The gap:** Washington's Public Records Act workflow for towns under 20k people, water and port districts, and fire districts. Washington's municipal research center, MRSC, actively publishes AI guidance for local governments ([MRSC](https://mrsc.org/explore-topics/technology/it/artificial-intelligence)).
- **Fit:** Good, but procurement is slow.
- **Confidence:** Medium-low, mainly because of sales-cycle risk.

### 6. Making local service businesses visible to AI assistants, by vertical
- **Evidence:**
  - BrightLocal reports AI use for local recommendations rose from 6% to 45% in a year ([BrightLocal](https://www.brightlocal.com/research/local-ai-visibility-study/)). That figure is from a vendor survey.
  - Google's checkout and booking protocol for AI agents (UCP) is moving toward local categories ([Google, May 2026](https://blog.google/products-and-platforms/products/shopping/shopping-updates-google-marketing-live)).
  - OpenAI pulled back on in-chat checkout ([Skift, Mar 2026](https://skift.com/2026/03/19/openai-pulled-back-on-checkout-google-is-pushing-ahead-travel-may-be-next/)).
- **The crowd:** Generic AI-visibility tools are swamped, including BrightLocal and Birdeye. One bootstrapped tool reports mid-five-figure monthly revenue within a year ([Indie Hackers](https://www.indiehackers.com/post/FkhE79ioFu4EpEpJOXsA), self-reported).
- **The gap:** Only vertical-specific structured data and booking hooks, for example marinas or specialty trades.
- **Confidence:** Low-medium. Platform rules change every quarter.

### 7. Buy a local service business and run it AI-native (micro-rollup)
- **Evidence:** General Catalyst runs this model at scale through Titan and Long Lake ([GC](https://www.generalcatalyst.com/stories/the-future-of-services)). Critics note that services businesses still don't get software valuations ([TechCrunch, Sep 2025](https://techcrunch.com/2025/09/28/the-ai-services-transformation-may-be-harder-than-vcs-think/)).
- **The gap:** Buy one Kitsap bookkeeping firm or MSP with an SBA loan and lift margins with your own tooling.
- **Fit:** Good, but it means operating a business with debt. It's calm only if the founder enjoys operating.
- **Confidence:** Medium, but it's a different life.

### 8. Dental and medical admin (insurance verification, billing)
This is listed for completeness. It's real but saturated: Zuub, LightSpun, VideaHealth AutoVerify, and several YC companies (Toothy, Patientdesk) ([Dentistry Today](https://www.dentistrytoday.com/zuub-secures-9-million-series-a-funding-to-transform-dental-revenue-cycle-automation/); [BusinessWire, Jan 2026](https://www.businesswire.com/news/home/20260114241532/en/VideaHealth-Launches-AutoVerify-to-Bring-Speed-and-Accuracy-to-Insurance-Eligibility-Checks)). **Confidence it suits a small team: low.**

---

## Traps

- **AI receptionists and home-services AI.** Avoca reportedly reached a $1B valuation (secondary source). Newo raised $25M ([SiliconANGLE, Feb 2026](https://siliconangle.com/2026/02/10/newo-lands-25m-bring-production-ready-ai-receptionists-small-businesses/)), Beside $32M ([Fortune, Nov 2025](https://fortune.com/2025/11/11/beside-ai-voice-startup-raises-32-million-ai-receptionist-for-small-business/)), plus Broccoli, Probook, UpSmith and Drillbit.
- **AI bookkeeping and accounting software.** Basis, Rillet, Puzzle and others are each funded at $50M–$1B+.
- **AI sales reps, note-takers, generic chatbots and horizontal agent builders.** YC's 2026 batches are 31–78% agent companies, depending on who counts ([FourWeekMBA](https://fourweekmba.com/ai-nearly-1-in-3-new-yc-startups-pitch-an-ai-agent-up-from-17/); [Extruct](https://www.extruct.ai/research/ycw26/)). Horizontal ideas will be cloned.
- **Regulation-driven demand.** The CMMC Phase II suspension shows a mandate can vanish. Build on recurring pain, not a deadline.
- **Pricing per outcome in regulated work.** If you sign the certificate or the filing, you carry errors-and-omissions liability. Keep a human approver and price per item, not per guarantee.
- **Building on someone else's platform.** Legacy vendors such as Applied and Kaseya can restrict API access. Ship your own agents and diversify connectors.
- **Survivorship bias in Indie Hackers numbers.** The $1M+ examples are self-reported, and I found no audited solo founder over $1M ARR in vertical AI built on legacy integrations.
- **Rollups that need leverage.** Debt does not make a business calm.

**Recommendation:** Start with thesis 1, sold through 3–5 Puget Sound MSPs. Run thesis 4 as consulting on the side to learn the work and fund the build.

**Data caveats:** Several figures come from vendor surveys or secondary write-ups: BrightLocal, Kaseya, the Avoca valuation and the owner-retirement numbers. I didn't open Bessemer's full PDFs; those figures come from their summary pages. Check the primary sources before quoting any of them.