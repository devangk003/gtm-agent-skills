# Skill Fixes — Issue Tracker

**Started:** 2026-05-07
**Status:** **Complete — 110/110 issues Done**
**Branch (planned):** `skill-surgical-fixes` — local commits ready, push pending user confirmation

## Plan Summary
Surgical fixes across 15 in-scope SKILL.md files (the 19 unmentioned skills were out of scope). Globals G1/G3/G5/G6 + Clarification Protocol applied to all 15; G2 (Verification/Sources) and G4 (Framework Disclosure) applied selectively to research/analysis or framework-using skills. Cap raised 120 → 150 lines per skill. P0 behavioral fixes (cold-email personalization-hook override, lead-scoring trio, lead-sourcing-linkedin browser-use parallel path) all landed.

## Decisions baked in
- **R1 (lead-sourcing-linkedin):** Option B — kept Sales Navigator path, added browser-use parallel path with Clarification Protocol
- **R2 (lead-scoring scoring.py):** Option B — documented expected path + check-then-generate flow; new `references/scoring-script-spec.md` describes contract
- **R3 (README example):** unchanged this pass
- **R4 (push target):** new branch `skill-surgical-fixes` (pending push confirmation)

## Final line counts (cap = 150)

| File | Lines | Cluster |
|---|---:|---|
| market-research | 127 | A |
| competitor-analysis | 132 | A |
| icp-definition | 130 | A |
| positioning-strategy | 133 | B |
| channel-strategy | 133 | B |
| competitive-intelligence | 133 | B |
| lead-sourcing-apollo | 137 | C |
| lead-sourcing-clay | 131 | C |
| lead-sourcing-web | 134 | C |
| lead-sourcing-linkedin | 140 | D |
| data-enrichment | 123 | D |
| lead-scoring | 134 | D |
| email-infrastructure-setup | 114 | E |
| cold-email-sequence | 131 | E |
| linkedin-outreach | 128 | E |

All under 150 ✓.

## New reference files created (6)
- `lead-sourcing-apollo/references/csv-schema.md`
- `lead-sourcing-clay/references/csv-schema.md`
- `lead-sourcing-web/references/csv-schema.md`
- `lead-sourcing-linkedin/references/csv-schema.md`
- `lead-sourcing-linkedin/references/browser-use-flow.md`
- `lead-scoring/references/scoring-script-spec.md`

---

## Backlog
*Empty — all issues moved to Done.*

## In Progress
*Empty.*

## Review
*Empty — auto-approved batch via "parallelize execution" signal.*

## Done

### #001 — File inventory
- **Completed:** 2026-05-07
- 32 SKILL.md files indexed; 15 in scope, 19 out; 5 filename mappings resolved.

### Cluster A — market-research / competitor-analysis / icp-definition
- **Issues completed:** #006, #007, #008, #016, #017, #018, #031, #032, #033, #045, #046, #047, #060, #061, #062, #068, #069, #070, #083, #084, #085, #098, #099, #100 (24 issues)
- **Diff highlights:**
  - Framework Disclosure at top of body in all 3 (TAM/SAM/SOM; Helmer 7 Powers + Porter 5 Forces; 100-pt scorecard + role-map + anti-ICP)
  - Clarification Protocol + Scope + Verification Requirements blocks inserted between intro and `## When to Use` in all 3
  - Confidence Score Legend before Quick Reference in all 3 (icp-definition combines tier-cutoff + confidence in 6 lines)
  - G6 conversions: market-research step 3 hard "return to intake", competitor-analysis step 2 "<3 → research more"
  - Output Format appended in all 3 with file-specific table specs
  - Per-file: competitor-analysis pricing-without-source rule (#099); icp-definition segment-boundary clarification pointer (#100)

### Cluster B — positioning-strategy / channel-strategy / competitive-intelligence
- **Issues completed:** #009, #010, #011, #019, #020, #021, #034, #035, #036, #048, #049, #050, #063, #064, #065, #071, #072, #073, #086, #087, #088, #101, #102, #109 (24 issues)
- **Diff highlights:**
  - Framework Disclosure (Dunford/JTBD/Category Design; Bullseye + 19-channels; signal taxonomy + intel workflow)
  - Clarification Protocol + Scope + Verification Requirements in all 3
  - Channel-Fit Score legend (channel-strategy); Confidence (positioning); Signal Strength (competitive-intelligence)
  - Channel Matrix table per spec #102; Signal Log table per #109
  - Test Mode prompt added as Procedure step 0 in competitive-intelligence (#109)
  - G6: no hard-block wording found outside Clarification Protocol itself in any of the 3 — already used recommendation language

### Cluster C — lead-sourcing-apollo / lead-sourcing-clay / lead-sourcing-web
- **Issues completed:** #012, #013, #014, #022, #023, #024, #037, #038, #039, #051, #052, #053, #074, #075, #076, #089, #090, #091, #103, #104, #105 (21 issues)
- **Diff highlights:**
  - Clarification Protocol + Scope + narrow Verification Requirements (derived-detail-only) in all 3
  - Confidence Score Legend before Quick Reference
  - G6: discover() / dry_run / robots.txt hard blocks all converted to A/B/C override patterns with `confidence: low — <reason>-overridden` flags
  - Search-criteria-width Clarification Protocol gate added
  - CSV schema documented in `references/csv-schema.md` per skill (overflow control)
  - Output Format inline in SKILL.md, links to schema reference

### Cluster D — lead-sourcing-linkedin / data-enrichment / lead-scoring
- **Issues completed:** #003, #004, #005, #015, #025, #026, #027, #040, #041, #042, #054, #055, #056, #066, #077, #078, #079, #092, #093, #094, #106, #107, #108 (23 issues)
- **Diff highlights — lead-sourcing-linkedin:**
  - **#106 BIG ADD:** Procedure step 0 path-pick (Sales Nav vs browser-use vs cancel); new "Alternative Path: Browser-Use Flow" section in SKILL.md; full step-by-step pushed to `references/browser-use-flow.md`
  - Manual-login rule (no credential handling); ToS warning + explicit confirmation gate
  - Direct-scraping REFUSE → soft override with explicit ack persisted + `confidence: low — scraping-overridden`
  - CSV schema in `references/csv-schema.md` (matches schema across the 4 lead-sourcing skills); `source = linkedin-sales-nav` OR `linkedin-browser-use`
- **Diff highlights — data-enrichment:**
  - Disconnected-sources Clarification Protocol (browser / CSV upload / skip+UNVERIFIED) per #108
  - TEMPLATE labelling rule added at natural reference point per #108
  - Manual-mode flow added as Procedure step 5a per #108
- **Diff highlights — lead-scoring (3× P0):**
  - **#003** never-empty-after-tool-call rule added to Procedure step 2; reinforced in Pitfalls + Verification #6
  - **#004** Procedure step 1 rewritten as check-then-generate against `${HERMES_SKILL_DIR}/scripts/scoring.py`; new `references/scoring-script-spec.md` documents contract
  - **#005** "must be enriched first" → soft-block Clarification Protocol (enrich / partial-data with reduced confidence / abort)
  - Framework Disclosure (ICP scorecard + BANT + CHAMP) at top of body
  - Tier-band + confidence Legend before Quick Reference

### Cluster E — email-infrastructure-setup / cold-email-sequence / linkedin-outreach
- **Issues completed:** #002, #028, #029, #030, #043, #044, #057, #058, #059, #067, #080, #081, #082, #095, #096, #097, #110 (17 issues; #096 closed as duplicate of #002)
- **Diff highlights — email-infrastructure-setup:**
  - **#110** Test Mode prompt as Procedure step 0
  - Step 8 readiness flag converted from implicit hard block to A/B/C soft override + lower-confidence flag
  - No Legend (no rubric in this skill); no Framework Disclosure (operational)
- **Diff highlights — cold-email-sequence (P0 #002):**
  - **#002** the personalization-hook rule converted from hard block to single-prompt 4-option Clarification Protocol (enrich / generic / skip / override)
  - Replaced wording: "Hard rule: touch with [unverified — needs check] hook is BLOCKED" → "Default rule: ... triggers Clarification Protocol — NOT a hard block"
  - Quick Reference row updated; Procedure step 2 rewritten with verbatim 4-option prompt
  - Explicit override callout: user override permitted on first request, no re-prompt, tag `personalization_status: lower-personalization`
  - New Pitfall: "Treating the hook rule as a hard gate — It is a default, not a wall"
  - Framework Disclosure (CCQ + Pain-Trigger-Outcome); Personalization-Hook Strength Legend
- **Diff highlights — linkedin-outreach:**
  - Step 1 "Block on gate failures" → Clarification Protocol soft override
  - Step 2 API/scraping refusal kept as legal-default-refuse but documented as override-with-explicit-ack-persisted (preserves ToS posture, allows G6 override)
  - Step 5 "Generic-no-context refused" → identical 4-option Clarification Protocol pattern to #002
  - Reply-Likelihood / Profile-Fit Legend
