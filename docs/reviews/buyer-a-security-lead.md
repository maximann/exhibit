# Simulated buyer review: deck A (Head of Security & Compliance, 150-person Series B SaaS)

_This is a simulated persona, reviewed by GPT-6.3 Astra on 2026-12-23. It is input for refining the decks, not market validation._

**Verdict:**
- Pilot: maybe, if it's demoed on a sanitized questionnaire first and the refund is in the contract.
- $1,250/mo: no, as pitched. Two AI features fit Starter, and Growth works out to about $250 per hour saved.
- Score: 4/10 today.

**Top objections:**
1. The flagship exhibit overclaims. ZDR plus logging off does not prove "never trains on customer data" (think of eval sets, fine-tuning pipelines and other providers).
2. Vendor trust and access scope: exact permissions, what leaves the environment, and how to revoke access.
3. Overlap with Vanta: show the round-trip. They refuse to keep two answer libraries or two trust centers.
4. Proof that a bank reviewer actually accepted an Exhibit artifact.
5. Production versus experiment versus dev: a merged PR isn't a deployment, and connectors can fail silently.

**Leaned in:** the drift screen. They want to see which customers received the affected answers, who owns the fix, and any contractual notification deadlines.

**Left cold:** the trust room. It's another destination to maintain, and a "Verified daily" badge next to "Never" is uncomfortable.

**Minimum v1 they'd buy:**
- Discover the production AI features, with engineering confirming the data flows.
- Complete a real questionnaire in its original format, with scoped, dated evidence and explicit unknowns.
- At least 60% supported first-pass answers, zero material unsupported assertions, and half the review effort.
- Detect a provider change and flag the affected approved answers.
- Export into the existing workflow. Nothing auto-published.

**Credibility notes:**
- Avoid absolutes like "every deal" and "every AI system in ten minutes".
- A signed snapshot proves the capture's integrity, not that the conclusion is correct.
- "Read-only, always" conflicts with GitHub checks and Vanta writes.
- Be explicit about what's live. Never use fabricated social proof.
