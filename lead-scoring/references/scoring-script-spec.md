# scoring.py — Documented Contract

Persistent path: `${HERMES_SKILL_DIR}/scripts/scoring.py`

## Purpose

Compute final lead score, tier, and qualification overlay from an enriched lead JSON record. Pure compute — no network calls, no API keys.

## Input

Enriched lead JSON (single record or array), conforming to the canonical Lead schema. Required fields: `lead_id`, ICP scorecard signals (pain, trigger, wtp, reach, ttv, strategic), enrichment status flags (email/phone/linkedin verification), BANT inputs, CHAMP inputs.

## Output

Per record:
```
{
  "lead_id": "<string>",
  "score": <int 0-100>,
  "tier": "T1" | "T2" | "T3" | "Anti-ICP",
  "reasons": ["<short rationale 1>", "<short rationale 2>", ...],
  "bant": {"budget": "...", "authority": "...", "need": "...", "timing": "..."},
  "champ": {"challenges": "...", "authority": "...", "money": "...", "prioritization": "..."},
  "confidence": "H" | "M" | "L"
}
```

## Score formula

`final_score = clamp(scorecard_total + bant_adjustment, 0, 100)`
where `scorecard_total = sum(weight_i * dimension_score_i)` per the ICP scorecard (Pain 25 / Trigger 20 / WTP 20 / Reach 15 / TTV 10 / Strategic 10 = 100). `bant_adjustment`: 4 confirmed → +5; 3+ confirmed → +3; mostly unknown → −5.

BANT and CHAMP are applied as **overlay flags**, not score multipliers, except for the BANT adjustment above. Tier mapping: T1 ≥75, T2 55–74, T3 40–54, Anti-ICP <40. `[unverified]` critical fields cap the score at 60 and force `confidence: "L"`.

## CLI

`python scoring.py --in <enriched_leads.json> --out <scored_leads.json> --rubric <icp_rubric.json>`
