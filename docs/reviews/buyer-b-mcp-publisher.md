# Simulated buyer review: deck B (VP Eng, 80-person SaaS with a public MCP server)

_Simulated persona, reviewed by Claude Fable 5.2 on 2026-12-23. Input for refining the decks, not market validation._

**Verdict:**
- Free scanner: yes, this week. Adoption is likely, about 8/10.
- Verified at $299/mo: not yet. No security team has yet been shown to accept the report.
- Purchase score: 4/10. That rises to 7 if a prospect's security team pre-agrees to accept the report, and drops to 2 if Snyk ships an equivalent.

**Top objections:**
1. Nobody on the relying side knows us. The report is worth only what the blocking security team says it is.
2. Snyk, which owns mcp-scan, could bundle this. GitHub owns the PR surface.
3. Black-box scans can't know what a handler actually uses or forwards. Be honest that this needs source access or heuristics.
4. A hosted scan against a live server contradicts "nothing leaves your machine" and "read-only".
5. Vendor durability.

**Leaned in:** the PR check. An over-broad scope caught on the PR that introduced it, with a suggested diff, is a real engineering control.

**Left cold:** the allowlist ("in design" while carrying the whole value) and the README badge.

**What would make "Verified" mean something:**
- Public methodology mapped to the MCP spec security guidance and OWASP.
- Reproducibility: the buyer can re-run the open scanner and get the same signed result. This is the real edge, so lead with it.
- Honest scope stated on the report.
- Published detection rates against a vulnerable corpus.
- Named security teams that accept it.
- Export to Vanta, Drata and trust centers.
- Our own SOC 2.

**Minimum v1:**
- A CLI and GitHub Action against a local or staging server with a user-controlled token.
- CIMD and auth checks, scope-versus-use, description poisoning, and description diffs across releases.
- SARIF output.
- A signed PDF and JSON report the user can host themselves.

**Credibility notes:**
- Say solo, and say it first. "We / small team" will kill trust if discovered later.
- Drop "approves in one click".
- The DCR deprecation is a to-do, not an emergency.
- The 64.9k registry count is mostly hobby servers.
- The generic thesis stats are filler for this buyer.
- Fix the speaker-note typo on b-report.
