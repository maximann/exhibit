# Simulated buyer review: deck C (owner of a 12-person Seattle MSP with 70 clients, ConnectWise + NinjaOne)

_Simulated persona, reviewed by Claude Fable 5.2 on 2026-12-23. This is input for refining the decks, not market validation. The competitor claims come from the model's own knowledge and still need verifying._

**Verdict:**
- **Pilot on 5 clients:** yes, if it's free or nearly free and access is scoped to those tenants only.
- **$79 per client across the book:** no. 70 clients would cost about $66k a year, the price of a junior tech. They would enrol 10–15 clients at most.
- **Resale at $200+:** only for larger clients, and only bundled into a compliance tier.
- **Score:** 4/10, rising to 6–7 with real carrier forms, PSA tickets, scoped access and tiered pricing.

**Top objections:**
1. **Liability.** A pre-filled insurance attestation under the MSP's logo means the MSP's errors-and-omissions cover pays if it's wrong.
2. **One more console.** Gaps must become ConnectWise tickets, with no daily login.
3. **Overlap with existing tools:**
   - M365 Lighthouse and Secure Score
   - CIPP and Liongard for drift
   - ScalePad for QBRs
   - Purview for Copilot oversharing
   - carrier scans and portals (Coalition, Cowbell)

   The only new piece is mapping all that onto the real form.
4. **Vendor risk.** A tiny vendor holding tokens to 70 tenants is a Kaseya-style target. The "small team" versus solo-founder mismatch would end the call.
5. **Billing mismatch.** The value is annual but the bill is monthly.

**Leaned in:** the insurance application, with dated snapshots ("what did MFA look like the day you signed?"). AI exposure came a close second.

**Left cold:** the QBR pack. The thesis slide about PR review time and SOC 2 is irrelevant to them.

**To trust the vendor they want:**
- the exact GDAP roles and Graph permissions (Global Reader, Security Reader);
- read-only ConnectWise and NinjaOne scopes;
- per-tenant onboarding and revocation;
- token storage details and LLM disclosure;
- a pen test and a SOC 2 date;
- our own cyber and errors-and-omissions cover;
- a breach-notification SLA and a BAA;
- honest headcount, plus a bus-factor plan and full export.

**Minimum v1:**
- M365 via GDAP;
- NinjaOne, ConnectWise, the EDR and the backup vendor;
- the real carrier forms, via PDF upload and mapping;
- gaps sent to the PSA as tickets;
- a white-label PDF and a multi-year evidence archive;
- the AI-exposure report;
- tiered or per-user pricing;
- no QBR.

**Naivety notes:**
- Telemetry answers only about half of an insurance application.
- "21 of 22 have MFA" means **No** on a yes/no form.
- The RMM's device count misses unmanaged devices.
- Carriers rely on signed attestations plus their own outside scans. Evidence matters at claim time, so sell defensibility.
- GDAP is per client and expires.
- Detecting ChatGPT use only sees single sign-on users.
