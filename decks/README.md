# Sales-call decks

Each deck is a simulated 30-minute sales call:
1. **Company background.** The `co-*` slides, shared across decks.
2. **Pitch.**
3. **Demo.** Product screens that double as the product spec.
4. **Pricing and next steps.**

| Deck | Buyer | Source | Artifact (private to owner) |
|---|---|---|---|
| A. AI trust evidence | Security/compliance lead at a SaaS company shipping AI | `a-ai-trust/` | https://claude.ai/artifact/9LQiJtGWwTMeCgMkqXzzET |
| B. MCP server trust | Eng/product lead publishing an MCP server | `b-mcp-trust/` | https://claude.ai/artifact/NiyLLYCyBMP7q6BRCEFABS |
| C. MSP evidence packages | MSP owner / vCISO | `c-msp/` | https://claude.ai/artifact/FH4YjGjWuav3VgmX1UCNe9 |

## Format
- Slides-artifact format: `project/deck.json` (index), `project/deck.css` (shared look), `project/slides/<id>.html` (one `<section>` per slide, speaker notes in `<aside>`).
- Images live in `assets/`. Each deck's `blobs.json` maps artifact blob ids to local files.
- Local contact sheet: `python3 tools/preview.py <deck-dir>` writes `<deck-dir>/preview.html`.
- **Look:**
  - Colors: Ink `#0F1B2D`, Paper `#F5F3EC`, Amber `#E8A33D`.
  - Typefaces: Space Grotesk (headings), Inter (body), JetBrains Mono (evidence tags).
  - Type scale: 120/72/44/32/24.
- **Shared slides:** if you change a `co-*` slide, copy it to all three decks.

## Status (2026-12-23)
- **Simulated buyer reviews** are in `docs/reviews/`. All three decks scored 4/10, which led to north star v1 (`docs/north-star.md`).
- **Honesty fixes applied to the shared slides:** solo founder stated, demo status labelled, calibrated claims, runs in your environment.
- **Pitch and demo slides** have not been reworked to v1 yet. Next deck pass: lead with the moment of change (drift, PR check, dated snapshot) and calibrated ratings; drop trust room, badge, allowlist and QBR as hero screens.
