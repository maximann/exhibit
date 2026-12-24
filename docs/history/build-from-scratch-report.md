# Build-from-scratch report: panel-reviewed (2026-12-23)

Third report, following `side-income-report.md` (consulting) and `build-options-report.md` (which included buying a business). The constraints for this round:
- No consulting and no acquisitions: build from first principles.
- Employer caution is limited to security and AI-agent infrastructure products.

## How the ideas were found

The earlier rounds showed that dreaming up niche ideas from a desk fails: in 6 of 8 niches, someone had already shipped the obvious app. So this round used two different lenses:

1. **Founder edge.** Developer and infra products where your FAANG Postgres, cloud and distributed-systems experience is the advantage. 17 candidates went through a competitor search and 4 survived. Killed: flaky tests, Terraform drift, backup verification, on-call analytics, vacuum/bloat advisors, CI cost, migration linting, feature-flag cleanup, DORA metrics, small-team cloud cost, k8s right-sizing, LLM cost, and incident tooling. All of these already have free or cheap tools.
2. **Demand signals.** Forced migrations and product shutdowns that leave users stranded (about 15 signals checked, 5 survived).

A two-reviewer panel then judged the survivors: an adversarial fact-checker (26 searches) and an operator/expected-value analyst.

## Verdicts

| Idea | Fact-check | Operator/EV score | Outcome |
|---|---|---|---|
| **Postgres query-plan regression tool (QueryDiff), with "upgrade check" folded in** | Weakened: free N+1 GitHub Actions already exist (n1scan, sql-critic, querydig). The paid tier comparing CI plans against production statistics is still open; Datadog's version is enterprise-only and in preview. | **8/10**. P($1k MRR by month 12) ≈ 25%, P($5k by month 24) ≈ 12–15%. Expected MRR ≈ $650 / $1.9k / $3.1k at months 12/24/36. Expected exit value ≈ $95k. | **Build: the long-term bet** |
| Microsoft To Do → Planner tenant migrator | **Verified.** All To Do apps retire June 30, 2027. Tasks don't migrate. ShareGate explicitly doesn't support it. Carly is per-user only. | 3/10. One-time revenue, about $5–10k cash total, zero exit value, competes for your launch-quarter hours. | **Optional cash sprint** (see the decision below) |
| Postgres upgrade rehearsal (standalone, for RDS) | Gap verified. RDS PG14 standard support ends about Feb 28, 2027; Extended Support costs ≈ $0.10/vCPU-hr. The MVP would ship too late for that wave. | 5/10 | Fold into QueryDiff as a feature |
| Forge rebuilds of abandoned Atlassian Connect apps | Weakened. Connect end of support (Jan 31, 2027) is confirmed, but apps don't stop working that day, rebuilds can't import customer data, and no specific abandoned app was found. | 5/10 | Only if a 2-hour check of forge-apps.com finds 2+ "red" apps with 1,000+ installs |
| NATbill (AWS network cost attribution) | Near-kill. Vantage Network Flow Reports, AWS-native features and free scripts already cover it. | 6 → dropped | Dropped |
| Pulumi cost estimates in PRs | Tiny market; Infracost or Pulumi could ship it overnight. | 4 | Dropped |
| Azure Deployment Environments replacement | Retires Feb 22, 2027; the MVP would ship after that. | 3 | Killed |
| .pub converter | Affinity imports .pub for free, and 5+ free converters exist. | 2 | Killed |
| Stocky replacement | Crowded field | 2 | Killed |
| Daily puzzle game | n/a | Hobby | Fine at ≤2 h/week, for fun only |

---

## Recommendation: build the Postgres query-plan regression tool

**What it is:** a GitHub Action that captures every SQL query your test suite runs, then diffs the queries and their EXPLAIN plans against the base branch. It posts a pull-request comment listing new queries, new sequential scans, N+1 patterns, and plan regressions.

**Positioning.** Lead with what the free tools don't do:
- **Compare CI plans against production statistics.** Import planner stats (Postgres 18 stats export) so CI plans match what production would actually choose. No self-serve tool does this today.
- **Upgrade check.** Run the same suite on Postgres N and N+1 and diff the plans. The hook is RDS end-of-support deadlines: PG14 around Feb 28, 2027, and PG15 around 2028.
- **Work with any ORM** (Rails, Django, Prisma, Drizzle) and keep noise low. Noise is what gets this kind of tool uninstalled, and judging it well is where your production-Postgres experience is the moat.
- The free N+1 tier only exists to fill the funnel. It isn't the product, because n1scan and sql-critic already give that away.

**Why this one:**
- It is a real founder-market fit.
- It earns recurring B2B revenue.
- Every PR comment is seen by every reviewer, which spreads the product for free.
- It runs in the customer's CI, so the only thing that leaves their environment is query shapes. That means light security questionnaires and no IAM access to customer accounts.
- It's the one idea the panel thought a senior engineer would still enjoy in month 20.

**Price:** free for open source; about $49/month per team; about $149/month Pro (production stats, upgrade check, history, Slack). Bill through Paddle or Stripe Managed Payments, which handle sales tax.

**Risks:**
- Noise or false positives lead to uninstalls.
- Datadog or a free tool adds production-stats comparison.
- Copilot code review starts doing a weak version.
- Variation between CI setups makes support time-consuming.

### 12-week plan (~10 h/week, starting around Dec 29)

| Week | Milestone |
|---|---|
| 1 | **Capture.** A setup step runs `ALTER DATABASE … SET session_preload_libraries='auto_explain'` and `ALTER SYSTEM SET log_min_duration_statement=0` + `pg_reload_conf()`. This is needed because GitHub service containers can't take startup flags. Dump the logs as a build artifact. Test on one Rails repo and one Django repo. |
| 2 | **Normalize.** Fingerprint queries with pg_query, collapse literals and IN-lists, and detect N+1 (the same fingerprint run N or more times in one test). |
| 3 | **Diff.** Compare base and head: new fingerprints, new sequential scans on large tables, rising query counts. Render as a Markdown PR comment. |
| 4 | **Gate A (offline).** Replay about 300 historical PRs across about 15 open-source Postgres apps (Discourse, Mastodon, Saleor, cal.com, …). **Pass:** at least 1 true positive per 25 PRs, and no more than 25% false positives. **Fail:** stop. |
| 5 | Noise controls: an ignore file, severity thresholds, and a collapsed comment when nothing new is found. |
| 6 | Package as an Action (no code-access app). Landing page plus waitlist showing real prices. Write a data post from the Gate A results. |
| 7 | **Launch 1.** A Show HN post along the lines of "We replayed 300 PRs from popular OSS Postgres apps; here are the regressions that shipped." Also post to r/PostgreSQL, r/rails and r/django, and pitch Postgres Weekly and Ruby Weekly. |
| 8 | **Gate B.** At least 40 installs, at least 10 on private repos, and at least 50% still active after 14 days. |
| 9 | Paid tier live ($49 per team). Production-statistics import is the headline Pro feature. |
| 10 | Upgrade check: a matrix job that diffs plans between PG N and PG N+1. |
| 11 | **Launch 2:** "Is your app ready for the next Postgres version? Free plan-diff in CI," timed to the RDS end-of-support news. |
| 12 | **Gate C.** At least 3 paying teams, or at least 15 active private installs with at least 3 asking for production stats or the upgrade check. |

**Kill or pivot:**
- **Kill:** Gate A fails, or there are fewer than 15 installs after both launches, or more than 60% of installs churn in the first week.
- **Pivot:** if Gate C passes but conversion is under 2%, lead with the upgrade check as the entry product and test a $19 tier.
- **Scale:** past $300 MRR by month 6, add history and trends and a GitLab version.

---

## A decision for you: the To Do → Planner cash sprint

This is the only verified "nobody has built this" gap, and it disappears on **June 30, 2027**. The reviewers disagreed on it:

- **Fact-checker: do it.** The tool genuinely doesn't exist at tenant scale. Build a Graph API app an admin consents to once: dry-run report, To Do lists recreated as Planner plans, shared lists rebuilt. Sell it at $299–999 per tenant or $99/month for MSPs, through AppSource, r/sysadmin and r/msp. **It must ship by February.**
- **Operator/EV analyst: skip it.** It earns about $5–10k total, is worth $0 afterwards, and adds AppSource and publisher-verification delays. Microsoft or ShareGate could add the feature. And it consumes the first 6–8 weeks of QueryDiff, which is the window that matters most.

**Middle path:** do it only if you can add hours *beyond* the 10 h/week (holidays, weekends) **and** two 1-hour checks pass first:
1. Microsoft Graph supports application-only (tenant-wide) access to To Do and Planner.
2. Carly can't do tenant-wide migrations.

Otherwise, skip it.

---

## Setup (about 1–2 hours plus ~$1.2–3.5k in year 1)
- WA LLC and business license; terms-of-service and privacy templates.
- Paddle or Stripe Managed Payments as merchant of record: they handle sales tax, which WA has charged on SaaS since Oct 2025. Avoid Lemon Squeezy, which is being folded into Stripe.
- Separate personal accounts and laptop for the side business.
- Optional: a one-paragraph email to your employer saying the product isn't security or AI-agent related.
