# Skill Fixes — Final Change Report

**Date:** 2026-05-07
**Workflow:** [SKILL_FIXES_KANBAN.md](SKILL_FIXES_KANBAN.md)
**Status:** All 110 issues Done. Local commit pending push to new branch `skill-surgical-fixes`.

## Top-line summary

- **15 SKILL.md files edited** (the 19 unmentioned skills were untouched)
- **6 new reference files created** (4× CSV schemas, 1× browser-use flow, 1× scoring script spec)
- **All edited files ≤150 lines** (cap raised from 120 → 150 for this pass; no file pushed past 140)
- **Behavioral fixes (#002–#005) all landed** — including the highest-priority cold-email personalization-hook soft override and the lead-scoring P0 trio
- **lead-sourcing-linkedin** kept Sales Navigator as one path, added browser-use as a parallel path with manual-login + ToS gate (per R1=B)

The single most important behavioral change — **ask, don't assume; ask, don't refuse** — propagated to every in-scope file via the verbatim Clarification Protocol block, plus G6 soft-block conversions wherever hard refuse/block wording was found.

---

## Per-file change log

### `market-research/SKILL.md` — 127 lines
**Issues:** [#006](SKILL_FIXES_KANBAN.md#006), [#016](SKILL_FIXES_KANBAN.md#016), [#031](SKILL_FIXES_KANBAN.md#031), [#045](SKILL_FIXES_KANBAN.md#045), [#060](SKILL_FIXES_KANBAN.md#060), [#068](SKILL_FIXES_KANBAN.md#068), [#083](SKILL_FIXES_KANBAN.md#083), [#098](SKILL_FIXES_KANBAN.md#098)
- Added Framework Disclosure (TAM/SAM/SOM triangulation) at top of body
- Inserted Clarification Protocol + Scope (market sizing reports) + Verification Requirements between intro and `## When to Use`
- Confidence Score Legend (`[H]/[M]/[L]`) before Quick Reference
- G6: Procedure step 3 hard "return to intake" converted to default-safe + override
- Output Format appended (Market Size / Trends / Segments / Competitors / Risks / Sources / Assumptions to Validate; 600–1,200 words)

### `competitor-analysis/SKILL.md` — 132 lines
**Issues:** [#007](SKILL_FIXES_KANBAN.md#007), [#017](SKILL_FIXES_KANBAN.md#017), [#032](SKILL_FIXES_KANBAN.md#032), [#046](SKILL_FIXES_KANBAN.md#046), [#061](SKILL_FIXES_KANBAN.md#061), [#069](SKILL_FIXES_KANBAN.md#069), [#084](SKILL_FIXES_KANBAN.md#084), [#099](SKILL_FIXES_KANBAN.md#099)
- Framework Disclosure (Helmer 7 Powers + Porter 5 Forces) at top
- Clarification Protocol + Scope + Verification Requirements blocks
- Per-file pricing rule (#099) inside Verification Requirements: pricing must be cited or `[UNVERIFIED]`, never estimated
- Confidence Legend; G6 step 2 "<3 → research more" converted
- Output Format with Competitor Profile + Comparative Matrix specs (800–1,500 words)

### `icp-definition/SKILL.md` — 130 lines
**Issues:** [#008](SKILL_FIXES_KANBAN.md#008), [#018](SKILL_FIXES_KANBAN.md#018), [#033](SKILL_FIXES_KANBAN.md#033), [#047](SKILL_FIXES_KANBAN.md#047), [#062](SKILL_FIXES_KANBAN.md#062), [#070](SKILL_FIXES_KANBAN.md#070), [#085](SKILL_FIXES_KANBAN.md#085), [#100](SKILL_FIXES_KANBAN.md#100)
- Framework Disclosure (100-pt scorecard + role-map + anti-ICP, opinionated framework)
- Clarification Protocol + Scope + Verification Requirements
- Combined Legend (Tier cutoffs + Confidence) at 6 lines
- Per-file segment-boundary clarification pointer (#100) added to Procedure step 2
- G6: existing "0 customers → hypothesis-only, confidence cap Low" already conformed to soft-block pattern; preserved
- Output Format (ICP Profile / Anti-ICP / Buying Committee table / Trigger library; 800–1,500 words)

### `positioning-strategy/SKILL.md` — 133 lines
**Issues:** [#009](SKILL_FIXES_KANBAN.md#009), [#019](SKILL_FIXES_KANBAN.md#019), [#034](SKILL_FIXES_KANBAN.md#034), [#048](SKILL_FIXES_KANBAN.md#048), [#063](SKILL_FIXES_KANBAN.md#063), [#071](SKILL_FIXES_KANBAN.md#071), [#086](SKILL_FIXES_KANBAN.md#086), [#101](SKILL_FIXES_KANBAN.md#101)
- Framework Disclosure (Dunford / JTBD / Category Design) with explicit "user picks via Clarification Protocol" note (#101)
- Clarification Protocol + Scope + Verification Requirements
- Confidence Legend; Output Format with Differentiator + Alternatives table specs
- G6: no hard-block wording found outside Clarification Protocol — recommendation language preserved

### `channel-strategy/SKILL.md` — 133 lines
**Issues:** [#010](SKILL_FIXES_KANBAN.md#010), [#020](SKILL_FIXES_KANBAN.md#020), [#035](SKILL_FIXES_KANBAN.md#035), [#049](SKILL_FIXES_KANBAN.md#049), [#064](SKILL_FIXES_KANBAN.md#064), [#072](SKILL_FIXES_KANBAN.md#072), [#087](SKILL_FIXES_KANBAN.md#087), [#102](SKILL_FIXES_KANBAN.md#102)
- Framework Disclosure (Bullseye + 19-channels Weinberg/Mares)
- Verification Requirements with per-channel `[UNVERIFIED]` rule for CAC/audience/conversion claims
- Channel-Fit Legend; Channel Matrix per spec #102 (`Channel | Fit [H/M/L] | Estimated CAC [Sn] | Audience Reach [Sn] | Effort | Recommendation`)

### `competitive-intelligence/SKILL.md` — 133 lines
**Issues:** [#011](SKILL_FIXES_KANBAN.md#011), [#021](SKILL_FIXES_KANBAN.md#021), [#036](SKILL_FIXES_KANBAN.md#036), [#050](SKILL_FIXES_KANBAN.md#050), [#065](SKILL_FIXES_KANBAN.md#065), [#073](SKILL_FIXES_KANBAN.md#073), [#088](SKILL_FIXES_KANBAN.md#088), [#109](SKILL_FIXES_KANBAN.md#109)
- Framework Disclosure (signal taxonomy + intel workflow + watch-list construction)
- **Test Mode prompt as Procedure step 0** (#109): dry run on one competitor / full run / cancel
- Signal Strength Legend (first-party / secondary / rumor); Signal Log table per spec

### `lead-sourcing-apollo/SKILL.md` — 137 lines
**Issues:** [#012](SKILL_FIXES_KANBAN.md#012), [#022](SKILL_FIXES_KANBAN.md#022), [#037](SKILL_FIXES_KANBAN.md#037), [#051](SKILL_FIXES_KANBAN.md#051), [#074](SKILL_FIXES_KANBAN.md#074), [#089](SKILL_FIXES_KANBAN.md#089), [#103](SKILL_FIXES_KANBAN.md#103)
- Clarification Protocol + Scope + narrow Verification Requirements (Apollo)
- Confidence Legend before Quick Reference
- G6: Step 4 `discover()` cost-cap hard block → A/B/C override with `confidence: low — cap-overridden`
- Search-criteria-width Clarification Protocol gate (#103)
- **New file:** `lead-sourcing-apollo/references/csv-schema.md`

### `lead-sourcing-clay/SKILL.md` — 131 lines
**Issues:** [#013](SKILL_FIXES_KANBAN.md#013), [#023](SKILL_FIXES_KANBAN.md#023), [#038](SKILL_FIXES_KANBAN.md#038), [#052](SKILL_FIXES_KANBAN.md#052), [#075](SKILL_FIXES_KANBAN.md#075), [#090](SKILL_FIXES_KANBAN.md#090), [#104](SKILL_FIXES_KANBAN.md#104)
- Same pattern as apollo, narrow Verification Requirements scoped to "Clay multi-source"
- G6: Step 5 dry_run → A/B/C override with `confidence: low — quote-skipped`
- **New file:** `lead-sourcing-clay/references/csv-schema.md`

### `lead-sourcing-web/SKILL.md` — 134 lines
**Issues:** [#014](SKILL_FIXES_KANBAN.md#014), [#024](SKILL_FIXES_KANBAN.md#024), [#039](SKILL_FIXES_KANBAN.md#039), [#053](SKILL_FIXES_KANBAN.md#053), [#076](SKILL_FIXES_KANBAN.md#076), [#091](SKILL_FIXES_KANBAN.md#091), [#105](SKILL_FIXES_KANBAN.md#105)
- Same pattern, narrow Verification scoped to "web search and job-board scraping"
- G6: robots.txt pitfall reframed as override-able with `confidence: low — robots-overridden` and basis recorded in `provenance` (default still respects)
- **New file:** `lead-sourcing-web/references/csv-schema.md`

### `lead-sourcing-linkedin/SKILL.md` — 140 lines
**Issues:** [#015](SKILL_FIXES_KANBAN.md#015), [#025](SKILL_FIXES_KANBAN.md#025), [#040](SKILL_FIXES_KANBAN.md#040), [#054](SKILL_FIXES_KANBAN.md#054), [#077](SKILL_FIXES_KANBAN.md#077), [#092](SKILL_FIXES_KANBAN.md#092), [#106](SKILL_FIXES_KANBAN.md#106), [#107](SKILL_FIXES_KANBAN.md#107)
- Clarification Protocol + Scope + narrow Verification Requirements
- **#106 BIG ADD:** Procedure step 0 path-pick (Sales Nav vs browser-use vs cancel); new "Alternative Path: Browser-Use Flow" section in SKILL.md; full step-by-step in `references/browser-use-flow.md`
- Manual-login rule (no credential handling); ToS warning + explicit confirmation gate
- G6: Step 2 "Direct-scraping → REFUSE" → soft override with explicit ack persisted + `confidence: low — scraping-overridden`
- **New files:** `lead-sourcing-linkedin/references/browser-use-flow.md`, `lead-sourcing-linkedin/references/csv-schema.md`

### `data-enrichment/SKILL.md` — 123 lines
**Issues:** [#026](SKILL_FIXES_KANBAN.md#026), [#041](SKILL_FIXES_KANBAN.md#041), [#055](SKILL_FIXES_KANBAN.md#055), [#078](SKILL_FIXES_KANBAN.md#078), [#093](SKILL_FIXES_KANBAN.md#093), [#108](SKILL_FIXES_KANBAN.md#108)
- Clarification Protocol + Scope + Enrichment Confidence Legend (G2 skipped per spec)
- **#108** Disconnected-sources Clarification Protocol added to Procedure step 2 (browser / CSV upload / skip+UNVERIFIED)
- **#108** TEMPLATE labelling rule added: "**TEMPLATE — DO NOT TREAT AS DATA**" wherever Anti-ICP enrichment template is referenced
- **#108** Manual-mode flow added as Procedure step 5a

### `lead-scoring/SKILL.md` — 134 lines
**Issues:** [#003](SKILL_FIXES_KANBAN.md#003), [#004](SKILL_FIXES_KANBAN.md#004), [#005](SKILL_FIXES_KANBAN.md#005), [#027](SKILL_FIXES_KANBAN.md#027), [#042](SKILL_FIXES_KANBAN.md#042), [#056](SKILL_FIXES_KANBAN.md#056), [#066](SKILL_FIXES_KANBAN.md#066), [#079](SKILL_FIXES_KANBAN.md#079), [#094](SKILL_FIXES_KANBAN.md#094)
- Framework Disclosure (ICP scorecard + BANT + CHAMP)
- Clarification Protocol + Scope + Tier-band/Confidence Legend
- **P0 #003:** "After every tool call, summarize what you received and what you'll do next. Never return an empty response after a tool call. If the tool result is empty or errored, surface that to the user with options." Added to Procedure step 2; reinforced in Pitfalls + Verification #6.
- **P0 #004:** Procedure step 1 rewritten as check-then-generate against `${HERMES_SKILL_DIR}/scripts/scoring.py`; "do not regenerate if already exists" pitfall added; new contract spec at `references/scoring-script-spec.md`
- **P0 #005:** "must be enriched first" → soft-block Clarification Protocol (enrich / partial-data with reduced confidence / abort), honored on first override
- **New file:** `lead-scoring/references/scoring-script-spec.md`

### `email-infrastructure-setup/SKILL.md` — 114 lines
**Issues:** [#028](SKILL_FIXES_KANBAN.md#028), [#057](SKILL_FIXES_KANBAN.md#057), [#080](SKILL_FIXES_KANBAN.md#080), [#095](SKILL_FIXES_KANBAN.md#095), [#110](SKILL_FIXES_KANBAN.md#110)
- Clarification Protocol + Scope; **no Legend** (no rubric); **no Framework Disclosure** (operational)
- **#110 Test Mode prompt** as Procedure step 0 (single-domain dry run / full setup / cancel)
- G6: Step 8 readiness flag "any gate fails → false" → A/B/C soft override with `lower-confidence` flag
- Output Format with DNS Record Plan + Warmup Schedule tables, ≤800 words/domain

### `cold-email-sequence/SKILL.md` — 131 lines  ⚠️ **P0 #002**
**Issues:** [#002](SKILL_FIXES_KANBAN.md#002), [#029](SKILL_FIXES_KANBAN.md#029), [#043](SKILL_FIXES_KANBAN.md#043), [#058](SKILL_FIXES_KANBAN.md#058), [#067](SKILL_FIXES_KANBAN.md#067), [#081](SKILL_FIXES_KANBAN.md#081), [#096](SKILL_FIXES_KANBAN.md#096) (#096 closed as duplicate of #002)
- Framework Disclosure (CCQ + Pain-Trigger-Outcome)
- **#002 Replaced wording:**
  - Intro: "Hard rule: touch with `[unverified — needs check]` hook is BLOCKED and routed to review queue" → "Default rule: ... triggers Clarification Protocol (enrich / proceed-generic / skip / override) — NOT a hard block"
  - Quick Reference row: "personalization_hook [verified] OR Touch BLOCKED" → "preferred; unverified → Clarification Protocol"
  - Procedure step 2: "drop unverified hooks (route to review queue)" → full 4-option Clarification Protocol prompt verbatim
- **#002 Added:**
  - Override callout under step 2: user override permitted on first request, no re-prompt, tag `personalization_status: lower-personalization`
  - New Pitfall: "Treating the hook rule as a hard gate — It is a default, not a wall"
  - Verification #1 updated to acknowledge override-tagged emails
- Personalization-Hook Strength Legend; Output Format with Sequence Plan + Per-Touch tables

### `linkedin-outreach/SKILL.md` — 128 lines
**Issues:** [#030](SKILL_FIXES_KANBAN.md#030), [#044](SKILL_FIXES_KANBAN.md#044), [#059](SKILL_FIXES_KANBAN.md#059), [#082](SKILL_FIXES_KANBAN.md#082), [#097](SKILL_FIXES_KANBAN.md#097)
- Clarification Protocol + Scope + Reply-Likelihood/Profile-Fit Legend
- G6: Step 1 "Block on gate failures" → Clarification Protocol soft override
- Step 2 API/scraping refusal kept as legal-default-refuse but documented as override-with-explicit-ack-persisted (preserves ToS posture, allows G6 override path)
- Step 5 "Generic-no-context refused" → identical 4-option Clarification Protocol pattern to #002

---

## What was NOT changed (out of scope this pass)

- The other 19 skill files (per your "no globals to unmentioned skills" decision)
- `README.md` (left as-is per R3 — the audit-fixes pass already rewrote it for the flat layout)
- `graph.json`, `schemas/lead.schema.json`, `crm-adapters/`, `tests/`, `scripts/*.py`
- The orphan `references/crm-mapping.md` files flagged in the original audit (still uncited in most skills)
- `tests/run.sh` is still hardcoded to nonexistent category subdirs and finds 0 skills (audit defect, not in scope here)

## What's next

1. Stage + commit on local branch `skill-surgical-fixes` (15 modified SKILL.md files + 6 new references/ files + this file + updated SKILL_FIXES_KANBAN.md).
2. Push to `origin/skill-surgical-fixes` (pending fresh PAT confirmation — see security note in chat).
3. Open PR against `main` from `skill-surgical-fixes` for review.
