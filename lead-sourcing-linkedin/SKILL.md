---
name: lead-sourcing-linkedin
description: Source leads via LinkedIn Sales Navigator by translating role-based and trigger-based ICP criteria into Sales Nav search URLs and filter recipes, executing via session-based tools or manual CSV export, and normalizing to the canonical Lead schema with strict ToS compliance. Use when the play is role/trigger-driven, when Sales Nav surfaces signals Apollo can't see, or when LinkedIn URL is required as the dedup key.
version: 2.1.0
author: Crewm8
license: MIT
metadata:
  hermes:
    tags: [GTM, Lead-Sourcing, LinkedIn, Sales-Navigator]
    related_skills: [icp-definition, lead-sourcing-apollo, lead-sourcing-clay, lead-sourcing-web, data-enrichment, lead-scoring]
    requires_tools: [terminal]
    config:
      - key: gtm.crm_url
        description: agentic-app CRM endpoint
        default: "http://localhost:4210"
      - key: gtm.crm_adapter
        description: "Which CRM adapter (agentic-app | csv | none)"
        default: "agentic-app"
      - key: gtm.sourcing_run_usd_cap
        description: Max spend per sourcing run
        default: "25"
      - key: gtm.sourcing_run_record_cap
        description: Max records per sourcing run
        default: "2000"
required_environment_variables:
  - name: AGENTIC_APP_TOKEN
    prompt: "agentic-app bearer token"
    required_for: "Pushing records to CRM"
---

# Lead Sourcing — LinkedIn

Source leads via Sales Navigator's role- and trigger-based search filters with strict ToS compliance. Emit search URLs + filter recipes, execute via session-based tools (PhantomBuster, HeyReach) or manual CSV export, normalize to the Lead schema. LinkedIn URL is the primary person dedup key. A parallel browser-use path exists for users without a Sales Nav seat (see Procedure step 0).

## Clarification Protocol

When you encounter any of the following, STOP and ask the user — do NOT make a silent assumption, and do NOT flatly refuse:
- Ambiguous or missing input
- A fork in approach (multiple valid frameworks, segments, scopes, or sources)
- A rule that would block progress
- An assumption that materially shapes the output
- Unverified data that a downstream step depends on

Present 2–4 concrete options with trade-offs and your recommendation.

**Format:**
> **Decision needed:** <what's being decided>
> **Options:**
> - A) <option> — trade-off
> - B) <option> — trade-off
> - C) <option> — trade-off
> **My recommendation:** <X> because <reason>.
> **Confirm or pick a different option before I continue.**

Refusing to proceed is NEVER the final answer. Every "block" must come with an override option. If the user picks an override, honor it on the first request — do not re-prompt the same block multiple times in one run.

## Scope

This skill ONLY produces LinkedIn-sourced lead CSV records (Sales Navigator OR browser-use path). Do not expand into adjacent topics. If the user's request implies adjacent scope, trigger Clarification Protocol with options to (A) stay in scope, (B) note the adjacent need as a follow-up, (C) hand off to a different skill.

## Verification Requirements (Derived Details Only)

The search action itself does NOT require web verification — LinkedIn returns are first-party for sourcing. However, every **derived person/company detail** that this skill or downstream skills will state as fact (titles, seniorities, company size, technographics) MUST be verified or marked `[UNVERIFIED]` before push.

- Tag derived details inline as `[H/M/L][Sn]`.
- Source URL goes in the lead record's `provenance` field.
- Unverified derived details belong in `## Assumptions to Validate`, NOT in the lead's main fields.

Sources are mandatory for derived claims. If you cannot cite a source, mark `[UNVERIFIED]`.

## When to Use

- "Find VPs who started their current role in the last 90 days"
- User wants role/trigger-driven plays — leadership shifts, recent hires, active LinkedIn presence
- Sales Nav surfaces signals Apollo can't see (fresh role changes, posts)
- User has a Sales Nav seat and needs search filters
- User exported Sales Nav CSV and wants it ingested
- LinkedIn URL is required as the primary dedup key

> **Legend — Confidence Score (derived fields)**
> - **[H]** — verified primary source (LinkedIn first-party, company website)
> - **[M]** — single secondary source (third-party DB, news article)
> - **[L]** — inferred (pattern guess, similar-company extrapolation)

## Quick Reference

| Concept | Value |
|---|---|
| Paths | Sales Navigator (seat required) OR browser-use (manual login, no seat) |
| Modes | API-substitute (PhantomBuster/HeyReach) / Manual (Sales Nav UI) / BYO (CSV) / Browser-use |
| Direct scraping | Default OFF — see browser-use ToS gate for throttled small-batch override |
| Primary merge key | `linkedin_url` — highest-confidence in this skill |
| Sales Nav UI cap | 25 leads/page; 1,000 results per search |
| Trigger filters | "Years in Current Position <1 year", "Posted on LinkedIn past 30d", "Changed jobs past 90d" |
| Email coverage | Sales Nav rarely surfaces email — `data-enrichment` mandatory next |
| PhantomBuster pacing | 50–100 profiles/day per session is safe |
| Compliance | Public-profile content only; session-based tools acceptable; direct-scraping refused |

## Procedure

0. **Pick the path.** Trigger Clarification Protocol: "Sales Navigator path or browser-use path? (A) Sales Nav (faster, requires seat) (B) Browser-use (manual login, no seat needed, lower throughput) (C) Cancel." Honor user choice on first response. If B, jump to "Alternative Path" section.
1. **Confirm ICP grounding.** Read ICP scorecard from `icp-definition`. Extract role map and trigger library. If absent, flag ungrounded and trigger Clarification Protocol with options to (A) proceed with default rubric (lower confidence), (B) load ICP first, (C) cancel.
2. **Determine mode.** Sales Nav seat + PhantomBuster/HeyReach key → API-substitute. Else seat alone → manual (output URL). Else CSV → BYO. Else → URL + recipe only. If user requests direct scraping outside the browser-use path, default to refusing and trigger Clarification Protocol with options (A) switch to browser-use throttled small-batch, (B) use BYO CSV, (C) override with explicit ToS acknowledgment (output flagged `lower-confidence: tos-override`).
3. **Translate ICP → Sales Nav filter set.** Map titles → `Title` (Boolean); seniority → `Seniority Level`; function → `Function`; geography → `Geography`; trigger-recency → `Years in Current Position <1 year`; active-poster → `Spotlights: Posted on LinkedIn past 30d`. Output: search URL + recipe. If pre-flight count is <20 or >5000, trigger Clarification Protocol on widening/narrowing the search criteria. Reference `${HERMES_SKILL_DIR}/references/linkedin-deep-reference.md` for filter patterns.
4. **Pre-flight: discover().** Small-batch PhantomBuster job (50 profiles) or user reports UI count. Surface count, cost, sample of 5. Wait for explicit authorization.
5. **Execute.** API-substitute: submit Phantom, collect CSV. Manual: user runs search, exports. BYO: user uploads CSV.
6. **Normalize to Lead schema.** LinkedIn URL is primary identity. Stamp provenance: `[verified: linkedin-sales-nav]` or `[verified: linkedin-browser-use]` for native fields; `[user-provided]` for BYO. Tag derived fields `[H/M/L]`. Email typically absent → tag `unverified`. Run `${HERMES_SKILL_DIR}/scripts/normalize_lead.py`.
7. **Dedup + compliance + push.** `linkedin_url` doubled in priority as merge key. Run `${HERMES_SKILL_DIR}/scripts/dedup_leads.py`. GDPR EU tagging; ToS reminder in run record. Run `${HERMES_SKILL_DIR}/scripts/push_to_crm.py`. Summary recommends `data-enrichment` MANDATORY next.

## Alternative Path: Browser-Use Flow (No Sales Navigator)

For users without a Sales Nav seat or who prefer manual control. Open LinkedIn in a browser session via the browser tool/MCP, then **prompt the user to log in manually** — never handle credentials, never request password/email/OTP/cookies. After confirmed login, drive search/scroll/extract through browser automation; throttle requests to mimic human behavior; respect ToS.

Before scraping at volume, surface the ToS gate: "LinkedIn ToS prohibits automated scraping at volume. Confirm: (A) proceed with throttled small-batch (≤50 profiles/day) (B) cancel. Acknowledge that you accept the ToS risk if proceeding." Honor user choice on first response.

Output uses the same CSV schema as the Sales Nav path, with `source = linkedin-browser-use`. **See `${HERMES_SKILL_DIR}/references/browser-use-flow.md` for full step-by-step.**

## Pitfalls

- Direct LinkedIn scraping outside the throttled browser-use path — forbidden by ToS; account-suspension and legal risk; default OFF and require explicit user override
- Skipping `data-enrichment` — LinkedIn rarely provides email; outreach without enrichment will bounce
- Promoting Sales Nav recency past freshness — "started 5 days ago" may be 5 weeks ago in reality
- Inventing LinkedIn URLs — profile URLs are predictable but fabricating them is forbidden
- Ignoring session-safety — aggressive PhantomBuster usage flags accounts; pace 50–100/day
- Mistaking "LinkedIn Member" privacy-mode profiles as skip-able — surface count, don't suppress

## Verification

1. `sales_nav_search_url` resolves to the same filter set on replay
2. Every record's LinkedIn URL is canonical (`/in/<handle>`, no tracking params)
3. Provenance tags accurately reflect source path (Sales Nav vs PhantomBuster vs BYO)
4. `data-enrichment` is recommended before any outreach run
5. Privacy-mode and partial profiles routed to review queue

## Output Format
- **Sections required:** Lead CSV, Run Summary, Assumptions to Validate
- **Tables / fields:** Per CSV schema in `${HERMES_SKILL_DIR}/references/csv-schema.md` — `lead_id`, `contact_name`, `contact_title_raw`, `contact_title_normalized`, `contact_seniority`, `contact_function`, `contact_linkedin_url`, `contact_email_primary`, `contact_email_status`, `contact_phone_primary`, `contact_phone_status`, `company_name`, `company_domain`, `company_industry`, `company_size_employees`, `company_size_band`, `company_location`, `company_tech_stack`, `signals` (JSON), `personalization_hook`, `source` (`linkedin-sales-nav` OR `linkedin-browser-use`), `source_query`, `source_run_id`, `freshness_date`, `provenance_<field>`
- **Length target:** Up to `gtm.sourcing_run_record_cap` records per run; Run Summary ≤300 words
- **File type:** CSV (UTF-8, RFC 4180) + markdown summary
- **Mandatory closing sections:** Run Summary (counts, mode, ToS posture), Assumptions to Validate (any `[UNVERIFIED]` derived fields), Recommended Next Skill (`data-enrichment`)
