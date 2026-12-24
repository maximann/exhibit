# Research: ai coding second order effects

_Research agent report, 2026-12-23._

I ranked six theses below. The lead idea survives, but only if it's repositioned. Plain "query-plan regression CI" for Postgres is already partly built by several companies, and a version of it has existed since 2021 without taking off. The stronger wedge is a guardrail for AI-written changes to Postgres that works across hosting vendors. It ranks #1, at medium-low confidence.

## The evidence base (be careful with it)
- **PR volume goes up, and review becomes the bottleneck.** Faros AI looked at about 10,000 developers in June 2025. Teams with high AI use merged 98% more PRs, review time rose 91%, and PRs got 154% larger. Its 2026 follow-up reports median review time up 441%, but that figure is from summaries only ([Faros, 2025](https://www.faros.ai/blog/ai-productivity-paradox-report-2025)).
- **More output, less stability.** DORA 2025 (about 5,000 respondents, survey closed July 2025) found AI now raises delivery throughput but is still tied to instability, acting as an "amplifier" of existing strengths and problems ([Google, Sept 2025](https://blog.google/technology/developers/dora-report-2025/)).
- **Quality.**
  - CodeRabbit (Dec 2025): AI-co-authored PRs had about 1.7× more issues. The sample is only 470 open-source PRs, and CodeRabbit sells review, so it has an interest ([CodeRabbit](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report)).
  - Veracode (July 2025): AI code introduced flaws in 45% of 80 curated tasks. That is a benchmark, not field data ([Veracode](https://www.veracode.com/resources/genai-code-security-report/)).
  - GitClear: copy-pasted lines rose from 8.3% to 12.3% of changed lines, and moved lines (its refactoring proxy) fell from 25% to under 10% (2021–24) ([GitClear](https://www.gitclear.com/write_only_mode_ai_research)).
  - METR found experienced developers were 19% slower with AI. That is one early-2025 snapshot of 16 developers ([METR, July 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- **CI load is rising.** From June 1, 2026, GitHub's Copilot code review uses Actions minutes on private repos ([GitHub changelog](https://github.blog/changelog/2026-04-27-github-copilot-code-review-will-start-consuming-github-actions-minutes-on-june-1-2026/)). Claims that Actions jobs tripled come from secondary blogs and are unverified.
- **Agents breaking databases.** Replit/SaaStr deleted a production database in July 2025 ([Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)). There are 2026 reports of PocketOS and Cursor agents deleting production databases. I only saw these in a single search summary, not primary sources.

## Ranked theses

**1. A guardrail for AI-written Postgres changes, across all hosts (the repositioned lead idea)**
- **Evidence:**
  - The incidents above.
  - Supabase publishes "defense in depth" guidance for its MCP server and recommends read-only mode ([Supabase](https://supabase.com/blog/defense-in-depth-mcp)).
  - In Xata Agent's own repo, an approval workflow for dangerous statements is still unchecked ([GitHub](https://github.com/xataio/agent)).
  - Neon says 80% of the databases it provisions are created by agents. That is the company's own claim ([The Register, June 2025](https://www.theregister.com/2025/06/10/snowflake_and_databricks_bank_postgresql)).
- **Incumbents:**
  - Atlas ships 50+ migration-safety checks and agent skills; reportedly its CI lint is now paid ([Atlas](https://atlasgo.io/use-cases/ai-safe-migrations)).
  - Bytebase has 200+ SQL review rules, AI review, and MCP gating ([Bytebase](https://docs.bytebase.com/sql-review)).
  - Squawk is a free, open-source linter.
  - Postgres.ai DBLab has had a migration checker using thin clones since 2021 ([PostgreSQL.org](https://www.postgresql.org/about/news/database-lab-engine-24-realistic-db-testing-in-github-actions-terraform-module-2261)).
  - pganalyze Query Advisor plus pg_stat_plans is moving into plan-regression detection ([pganalyze](https://pganalyze.com/blog/query-advisor-ga)).
  - Datadog has monitors that alert on explain-plan cost changes and an AI "Database Investigator" ([Datadog docs](https://docs.datadoghq.com/monitors/types/database_monitoring/)).
  - Neon (bought by Databricks for about $1B), Supabase ($10.5B valuation, June 2026, [TechCrunch](https://techcrunch.com/2026/06/05/supabase-doubles-valuation-to-10b-in-8-months/)), and Xata (acquired by ClickHouse) all build safety features, but only for their own platforms.
- **Who absorbs what:**
  - AI reviewers (CodeRabbit, Claude Code Review) will catch the problems visible in the diff text, such as a missing index or a locking ALTER. That makes pure lint a commodity.
  - pganalyze is the biggest threat to the plan-regression piece. It already has plan data from production and could add a pre-merge check cheaply.
  - Datadog finds problems after deploy and charges in AI credits, so it is not a direct pre-merge competitor.
  - DB vendors will only cover their own databases.
- **The remaining gap:**
  - It must be vendor-neutral and work on RDS, Aurora, Cloud SQL and self-hosted Postgres.
  - It should sit at the agent's access layer: a policy proxy or MCP layer that defaults to read-only, sends DDL to a branch or clone first, and records an audit trail.
  - It should rehearse the change on production-shaped data and check lock time, data loss, backfill correctness, and changes to grants or row-level security.
  - Plan diffs become one feature, not the product.
  - Warning sign: DBLab's 2021 migration checker never broke out. Pre-merge database testing alone has been a weak buyer pull.
- **Path to $2–3M ARR:** 150–250 teams at $800–1,500 a month. Sell to platform teams at Series B–D SaaS companies on RDS that let agents touch the database.
- **Fit:** Excellent (security, connectors, distributed systems).
- **Confidence:** Medium-low.

**2. Rehearsing Postgres major-version upgrades and migrations (a productized service plus a tool)**
- **Evidence:**
  - Migrations are getting cheaper, but proving behavior didn't change is not.
  - Query plans shift across major versions.
  - Moderne ($30M Series B, Feb 2025, [TechCrunch](https://techcrunch.com/2025/02/11/moderne-raises-30m-to-solve-technical-debt-across-complex-codebases/)) and Mechanical Orchard are going after enterprise and mainframe work.
  - Grit was absorbed into Honeycomb, and its product was retired ([Honeycomb, Apr 2025](https://www.honeycomb.io/blog/honeycomb-acquires-grit)).
- **Gap:** A "prove PG 13→17 won't regress" report: capture the workload, replay it on a clone, diff plans and latency. Upgrades are an event-driven budget trigger that buyers already pay for.
- **Path:** $15–40k per engagement, turning into an ongoing subscription. Margins like consulting at first.
- **Fit:** High.
- **Confidence:** Medium. It is a good beachhead that feeds #1. The risk is that it stays a services business.

**3. Posture management for coding agents in companies of 50–500 engineers**
This means inventorying Claude Code and Cursor settings, MCP servers, agent permissions, and secrets exposed on laptops.
- **Incumbents:**
  - Backslash raised $19M in Feb 2026 for exactly this ([SecurityWeek](https://www.securityweek.com/backslash-raises-19-million-to-secure-vibe-coding/amp/)).
  - Runlayer raised $11M ([TechCrunch, Nov 2025](https://techcrunch.com/2025/11/17/mcp-ai-agent-security-startup-runlayer-launches-with-8-unicorns-11m-from-khoslas-keith-rabois-and-felicis)).
  - Obsidian raised $85M and added Claude Code controls.
  - Capsule ($7M) and Ultra ($10M) also play here.
- **Gap:** VC-backed players sell top-down to enterprise CISOs, which leaves room for a cheap, self-serve tool for mid-market. But security buyers want vendor trust, and the platform makers (Anthropic, Cursor, GitHub) keep shipping admin controls.
- **Fit:** Very high.
- **Confidence:** Low-medium. This is a feature-shaped market with a fast-moving floor.

**4. Cost attribution and gating for CI on agent PRs**
- **Evidence:** GitHub now bills Actions minutes for AI review, PR volume is up, and agents push repeatedly.
- **Incumbents:** Trunk (about $28M, flaky tests and merge queue), Depot, Blacksmith, Buildkite, and GitHub itself, which cut runner prices.
- **Gap:** Cost broken down per agent or session, plus policy, for example "skip the full suite on retry pushes 2 through N."
- **Fit:** Platform background.
- **Confidence:** Low-medium. Runner vendors can add this as a dashboard.

**5. Blast-radius checks for agent-written infrastructure-as-code**
- **Evidence:** HashiCorp argues the bottleneck has moved from writing changes to verifying and approving them. Its Terraform MCP server ships with "apply" disabled by default ([HashiCorp](https://hashicorp.com/de/blog/hcp-terraform-is-the-control-plane-for-ai-driven-infrastructure)).
- **Incumbents:** Overmind, Terracotta (YC), and the Harness Blast Radius Agent.
- **Confidence:** Low. The space is crowded and the platforms are absorbing it.

**6. Deterministic checks for one stack, sold as a plugin that AI reviewers call**
The idea: instead of competing with CodeRabbit or Claude Code Review, be the verifier they call through a GitHub check or MCP. Examples are Rails, Django, or Prisma migration safety, or diffs of row-level-security policies.
- **Path:** Hard to reach $2M+ alone, but it is a good way to distribute #1.
- **Confidence:** Medium as a channel, low as a standalone business.

## Traps and crowded areas
- **General-purpose AI code review.**
  - CodeRabbit: $60M at $550M (Sept 2025), then $143M at $1.5B (Aug 2026). Sacra estimates about $40M ARR as of April 2026 ([TechCrunch](https://techcrunch.com/2025/09/16/coderabbit-raises-60m-valuing-the-2-year-old-ai-code-review-startup-at-550m/), [Sacra](https://sacra.com/research/coderabbit)).
  - Greptile: $25M Series A (Sept 2025); a later $50M Series B is unconfirmed.
  - Qodo: reported $70M Series B (March 2026), from one roundup only.
  - Cursor bought Graphite (Dec 2025, [TechCrunch](https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal)).
  - Anthropic launched Claude Code Review in March 2026 at roughly $15–25 per review ([Anthropic](https://claude.com/blog/code-review)).
  - Avoid this entirely.
- **AI-driven end-to-end and QA testing.** Momentic raised $15M (Nov 2025, [TechCrunch](https://techcrunch.com/2025/11/24/momentic-raises-15m-to-automate-software-testing)), QA Wolf, mabl and others are already here. It is services-heavy and crowded.
- **Slopsquatting / supply chain.** The risk is real: 19.7% of packages that LLMs recommended were hallucinated, mostly by open-source models ([USENIX Security 2025, via CSO](https://www.csoonline.com/article/3961304/ai-hallucinations-lead-to-a-new-cyber-threat-slopsquatting.html)). But Socket, Snyk, Endor and package registries own this.
- **Engineering-productivity analytics on AI impact.** Faros, LinearB and DX all compete here, and the field is consolidating.
- **Enterprise legacy migration platforms.** These need big sales motions (Moderne, Mechanical Orchard). Hypercubic raised a $5.3M seed in Aug 2026 for COBOL.
- **Anything that only checks the diff.** Frontier reviewers will catch it for free. A durable product needs something they don't have, such as runtime or production-shaped state, the customer's policy, or access control.

**Bottom line:** Keep the database focus, but sell control and proof (an access policy plus a rehearsal on production-shaped data), not plan diffs. Use #2 (upgrade rehearsal) as the first paid offer to test demand. The biggest threat to watch is pganalyze adding pre-merge checks.