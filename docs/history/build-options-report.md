# Building a product for side income: panel-reviewed report (2026-12-23)

Companion to `side-income-report.md`, which covered consulting. This round respects your preference: **build, don't consult.**

**Process:**
1. Four research agents worked separately on: vertical B2B SaaS; games; consumer and hobby apps; and the evidence on what separates indie products that reach $1k+ MRR.
2. 12 candidates went to a 4-person panel: a competitor fact-checker, an indie SaaS operator, an expected-value analyst, and a reviewer covering risk, time fit and employer conflict.
3. A final agent looked for real acquisition listings.

All figures are estimates, and the reviewers deliberately cut the more optimistic ones. Nothing here is legal or tax advice.

---

## The main finding

**Most niche AI apps you could think of from a desk have already been built.** The fact-checker found that in 6 of the 8 niches checked, someone had shipped the obvious AI app within the last 18 months, usually cheap or free:

| Niche | Already built by |
|---|---|
| Backflow-tester apps | 9 apps at $7–39/mo |
| Marine-surveyor AI | HullNote, Boat Assessor and others; only ~1,000 SAMS + ~800 NAMS members |
| Boat and plane co-ownership | PlaneBud, Coflyt, CleatCrew (free) and others |
| Used-boat pre-purchase reports | Boat Hound, £29.99 per report |
| Captain's license prep | Several apps; the official question pools are no longer public |
| Refrigerant leak logs | "Ref LeakLog" at $29/mo (nearly the same name) |

This matches the base rate. When building is cheap, **getting in front of customers is the scarce part, not the code.** It changes the strategy:

- **Buy the distribution instead of building it.** Purchase a small product that already has customers, then do the building on top of it.
- **Build only ideas you have inside knowledge of.** That means problems you see first-hand in a community or business you're already part of, not ones found by searching.

Other evidence that shaped the ranking:
- **B2B and recurring revenue win.** In Stripe's 2026 solo-founder data, the median B2B founder made more than 4x the median B2C founder at month 24.
- **Only paying customers count as validation.** One founder's 2,000 email sign-ups turned into 3 customers.
- **Games are long shots.** The median Steam game made about $249 in 2025. A first part-time game reaches $1k/mo sustained about 3–8% of the time.
- **Products have resale value.** Small SaaS sells at about 2.5–4x annual profit, so $3k MRR is worth roughly $90–120k.

---

## Recommendation

### 1. Main bet: buy a small, neglected software product and grow it

Panel: operator 7 (#1), EV analyst 7 (highest P($1k MRR by month 12) at ~35%), risk reviewer "OK with conditions".

**Why:**
- It skips the 0 → $500 MRR stage, where about half of new products die.
- Your engineering-manager experience and MBA are exactly what's needed to judge a deal, and AI coding agents make a codebase you didn't write manageable.
- You still get to build. The buying is just how you get customers.

**What to buy:**
- $300–1,500 MRR, at most about 3x annual revenue.
- At least 18 months old, churn under 5% a month, under 3 support tickets a week, async support only.
- B2B or prosumer: a SaaS, WordPress plugin, Shopify app, or mobile utility.
- **Nothing in security, identity, integrations/connectors, or AI agents.** These overlap with your employer's IP.
- A clear growth lever you can pull.

**Real listings found** (all figures from search snippets, unverified):

| Listing | Key figures | Notes |
|---|---|---|
| [Upsell Wizard (Flippa)](https://flippa.com/11827291-shopify-saas-app-with-367-merchants-670-mrr-5-year-track-record-4-2-rating-turnkey-recurring-revenue-with-major-growth-upside) | 367 paying merchants, $670 MRR, ~$296/mo profit, live since 2020. Asking **~$29k**, cut 55%. | AWS is about $350/mo, so trimming hosting could roughly double profit. Repricing and annual plans are further levers. Crowded category; depends on Shopify. Best fit found. |
| [WP/Woo plugin portfolio (Flippa)](https://flippa.com/12279112-profitable-wordpress-woocommerce-plugin-portfolio-50-plugins-8k-annualized-revenue-23-yoy-growth-zero-marketing-spend-massive-untapped-potential) | ~$520/mo profit, growing 23% a year, zero marketing so far | 50 separate codebases to maintain. |
| [TrustMRR](https://trustmrr.com/why-sell-on-trustmrr) | Revenue on its listings is verified through Stripe. | Worth browsing yourself. Acquire.com listings are anonymized, so they also need browsing by hand. |

**Capital caveat:** Seller financing appeared in only 13% of Acquire deals. The norm is 10–20% of the price, interest-free, over 1–2 years. **$8–10k down won't buy a $35k business.** Plan for one of:
- a deal priced at $20–28k (stale or price-cut listings, like Upsell Wizard's), or
- $15k+ down, justified by the revenue the business already earns. That fits your "more capital once there's traction" stance.

**Process (6 weeks at about 10 h/week):**

| Week | Steps |
|---|---|
| 1 | Get employer approval. Set up saved searches. |
| 2 | Screen 30 listings, sign NDAs on 8, ask sellers about churn, support tickets and hours. |
| 3 | Sign an LOI with 30-day exclusivity. |
| 4–5 | Due diligence: read-only Stripe/Partner access for 24 months of MRR and a churn cohort; a helpdesk export; build and deploy the code yourself; check every cost and how assets transfer; check standing on the platform. |
| 6 | Close through escrow. Transfer assets in this order: code, domain, listing, payments, email. |

Example LOI for a $32k deal:
- $9k at close.
- An $18k seller note over 18 months, secured by the IP.
- A $5k holdback, paid on day 90 if MRR is at least 90% of what it was at close.
- A 30–60 day handover and a 3-year non-compete.

**Growth plays after buying:**
1. **Raise prices and add annual plans in the first 60 days.** Keep existing customers on their current price for 6 months and raise the price for new customers by 30–50%.
2. **Add paid AI features to a stagnant tool in an unrelated field.** This uses your LLM and RAG skills where the IP risk is low.
3. **Rework the marketplace listing and onboarding.** Rewrite the app-store listing, cut the time to a first result to under 5 minutes, and ask for reviews when customers are happy. Then build adjacent products to cross-sell.

**Risks:**
- Your highest dollar exposure (about $24k if you sign a personally guaranteed note).
- Inheriting a declining or faked business. Strict due diligence is the defence.
- Platform risk from Shopify or WordPress.org.

### 2. Running alongside: a pipeline for testing ideas you have inside knowledge of

None of the desk-researched build ideas held up strongly. The two that survived, both weakened:

- **WUCIOA document audit for Washington HOAs.**
  - The Jan 1, 2028 deadline is real.
  - Conflicting provisions are overridden automatically, so "must amend" is overstated.
  - TrueHOA already sells AI audits.
  - Drafting amendments risks the unauthorized practice of law. It is legal only as a "flag and explain" tool, with WA attorneys doing the drafting.
  - Revenue is one-time and close to worthless after 2028. Viable only as a short sprint sold to HOA attorneys and management firms.
- **Refrigerant leak compliance.**
  - Residential and light commercial AC are exempt, so the market is commercial refrigeration only.
  - It competes with $29/mo Ref LeakLog and with ServiceTitan's built-in tracking.
  - EPA says leak management is "next" for reconsideration.

So new builds should start from **problems you see first-hand**: your hobbies, the communities you belong to, the businesses of family and friends, and the customers of the product you buy. Run each through this pipeline. One build at a time; two validation tests can run in parallel.

| Stage | Time | Gate to continue | Kill if |
|---|---|---|---|
| Screen | ~3h per idea | A sales channel reaching 500+ buyers without SEO; no free alternative that's good enough (30-minute search); outside the IP-risk area; buyers will purchase without a sales call | Any check fails |
| Validate | Weeks 1–3 | 3+ prepayments or LOIs at your target price, after contacting 50+ potential buyers | 1 or fewer payers |
| Build | ≤60h, AI-assisted | Paying pilot customers use it every week | Pilots stop within 30 days |
| Traction | Months 3–6 | 10+ paying customers or $500 MRR by month 6; churn under 5% | Under $300 MRR at month 6 |
| Scale or exit | Month 6+ | $1k MRR by month 9, then raise prices and add annual plans | Flat for 6 months: list it for sale at 3–4x profit |

### 3. A fun budget: one daily puzzle game, ≤2 h/week

If games appeal, this is the one game format the panel would allow:
- A small web game with a new puzzle each day, generated and checked by your own solver (your systems skills are the moat), with shareable results.
- Hard cap of 80–150 hours. Pre-generate 90+ days of boards so it needs no daily operations.
- Kill it if it has fewer than 1k daily players 4 months after launch.
- The analyst's view: it makes sense only if those hours come out of leisure time, not from the main bet.
- Skip web-portal game catalogs, Steam premium games, Roblox/UEFN and mobile hybrid-casual games as money plays.

---

## Expected outcome

EV analyst's portfolio model, mid case: validate, build or buy, with fallbacks.

| | Month 12 | Month 24 | Month 36 |
|---|---|---|---|
| Expected MRR | ~$600 | ~$1,350 | ~$1,960 |
| Expected cumulative net cash | about −$2k (down payment) | ~$6k | ~$23k |
| Expected asset value (net of debt) | ~$11k | ~$39k | ~$67k |

- Roughly $90k of expected value by month 36, around $60/h.
- About a **20% chance of ending with nothing**, compared with 45–60% for any single build.
- **Honest comparison:** consulting from the first report earned more per hour. Building earns less per hour, but leaves you owning an asset you can sell.

---

## Setup before anything else (year 1: about $1.2–3.5k)

1. **Get written approval from your employer before writing code or signing an LOI.** Suggested wording:
   > "I plan to build and sell [Product], a [subscription app for X / game] for [audience], on my own time with my own equipment and accounts. It does not relate to [Employer]'s business in security or AI security, will not use Company confidential information, code or resources, and I will not solicit Company customers or employees. I request written acknowledgment under RCW 49.44.140 and my PIIA that [Employer] claims no rights in it."

   Use separate GitHub, LLM and cloud accounts, and never use your work laptop.
2. **Business setup.** WA LLC (~$200) plus a state business license. Terms of service and privacy policy templates, plus about an hour of lawyer review. Tech E&O and cyber insurance (~$600–1,500/yr).
3. **Payments.** Use a merchant of record: **Paddle**, or **Stripe Managed Payments**, which replaces Lemon Squeezy (avoid Lemon Squeezy).
   - WA has charged sales tax on SaaS since Oct 2025. A merchant of record collects every state's sales tax and EU VAT for you.
   - Plain Stripe makes you the retailer, responsible for WA filings and other states' thresholds. It's only worth it above about $10k MRR.
   - App stores, Steam and Poki handle tax themselves.

---

## Killed in this round

| Idea | Reason |
|---|---|
| BackflowBuddy | 9 apps already at $7–39/mo |
| SurveyScribe | Market too small (under 2k surveyors) and AI apps already exist |
| Co-Own | 6+ new aviation apps, plus free boat apps |
| Buyer's Brief | Boat Hound already sells it; ChatGPT substitutes |
| Captain's License Coach | Free question banks and $695 courses that include the exam |
| Atlassian Forge gap app | Connector work too close to the employer's IP; Rovo and vendor ports are closing the gap |
| Steam premium game, portal game catalog, Roblox/UEFN, mobile hybrid-casual | Poor odds per hour |
| Tier2Ready, ClaimCheck, ReefRead, race scoring, tides tool, ferry, fishing-regulations, anchor-alarm and maintenance-log apps | Free alternatives, a deadline too close, or saturated |
