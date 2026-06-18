# GTM Agent Skills

**A complete go-to-market operator's playbook — 32 skills, 6 categories, any agent.**

> Built by [Crewm8](https://crewm8.ai) — a free, open-source skill graph for the agent ecosystem. **Hermes-native** — works with Hermes Agent, Claude Code, Factory Droid, Cursor, Windsurf, OpenClaw, OpenAI agents, and any markdown-skill-aware agent.

---

## What This Is

32 discrete, agent-agnostic skills covering every function of B2B GTM operations — from market intelligence and ICP definition through lead sourcing, outreach execution, sales conversations, pipeline management, and analytics. Each skill works independently and chains together for automated workflows.

- **32 SKILL.md files** (Hermes-conformant, ≤120 lines each), one per skill directory at the repo root
- **`references/`** deep-dive files inside each skill, loaded on demand — frameworks, worked examples, eval cases, CRM mapping
- **`scripts/`** helper scripts inside each skill, addressed via the `${HERMES_SKILL_DIR}` token — push-to-CRM, lead normalization, dedup, scoring
- **`schemas/lead.schema.json`** — canonical Lead record JSON Schema for validation
- **`graph.json`** — machine-readable skill dependency DAG
- **`crm-adapters/`** — pluggable CRM push (`agentic-app`, `csv`, `attio`, extensible)

> Categories below (Intelligence, Lead-Gen, Outreach, Conversations, Pipeline, Analytics) are conceptual groupings used in the dependency graph and skill index. **All 32 skill directories live flat at the repo root** — there are no category subdirectories on disk.

---

## Directory Structure

```
gtm-agent-skills/
├── README.md
├── graph.json                         Machine-readable skill dependency DAG
│
├── ab-testing-messaging/              ┐
│   ├── SKILL.md                       │  Each skill follows the same shape:
│   ├── references/                    │  ≤120-line SKILL.md, deep-dive
│   │   └── *.md                       │  reference docs in references/,
│   └── scripts/                       │  helper scripts in scripts/.
│       └── *.py                       │
├── campaign-management/               │
├── channel-performance/               │
├── channel-strategy/                  │
├── cold-calling/                      │
├── cold-email-sequence/               │
├── competitive-intelligence/          │
├── competitor-analysis/               │
├── conversation-intelligence/         │
├── crm-hygiene/                       │  ── 32 skill directories total ──
├── customer-feedback-analysis/        │
├── data-enrichment/                   │
├── discovery-call-prep/               │
├── email-infrastructure-setup/        │
├── follow-up-management/              │
├── handoff-protocol/                  │
├── icp-definition/                    │
├── icp-refinement-loop/               │
├── kpi-reporting/                     │
├── lead-scoring/                      │
├── lead-sourcing-apollo/              │
├── lead-sourcing-clay/                │
├── lead-sourcing-linkedin/            │
├── lead-sourcing-web/                 │
├── linkedin-outreach/                 │
├── market-research/                   │
├── multi-channel-cadence/             │
├── objection-handling-library/        │
├── pipeline-stages/                   │
├── positioning-strategy/              │
├── reply-classification/              │
└── revenue-forecasting/               ┘
│
├── crm-adapters/                      Pluggable CRM push targets
│   ├── agentic-app/push.py            POSTs JSON records to ${GTM_CRM_URL}/api/push
│   ├── csv/push.py                    Writes records grouped by entity_type to CSV
│   └── attio/push.py                  Upserts records into Attio (see attio/README.md)
│
├── schemas/
│   └── lead.schema.json               Canonical Lead record JSON Schema (Draft 2020-12)
│
└── tests/
    ├── run.sh                         Skill validator
    └── icp-definition/                Sample input + expected artifacts fixture
```

---

## Skill Graph

```mermaid
flowchart TD
  MR["market-research"]
  CA["competitor-analysis"]
  ICP["icp-definition"]
  PS["positioning-strategy"]
  CS["channel-strategy"]
  CI["competitive-intelligence"]

  SA["lead-sourcing-apollo"]
  SL["lead-sourcing-linkedin"]
  SC["lead-sourcing-clay"]
  SW["lead-sourcing-web"]
  DE["data-enrichment"]
  LS["lead-scoring"]

  EI["email-infrastructure-setup"]
  CE["cold-email-sequence"]
  LO["linkedin-outreach"]
  CC["cold-calling"]
  CM["campaign-management"]
  MC["multi-channel-cadence"]

  RC["reply-classification"]
  OH["objection-handling-library"]
  DP["discovery-call-prep"]
  FM["follow-up-management"]

  PS2["pipeline-stages"]
  CH["crm-hygiene"]
  HP["handoff-protocol"]
  CI2["conversation-intelligence"]
  RF["revenue-forecasting"]

  AB["ab-testing-messaging"]
  CP["channel-performance"]
  CF["customer-feedback-analysis"]
  KR["kpi-reporting"]
  IR["icp-refinement-loop"]

  MR --> ICP
  CA --> PS
  ICP --> PS
  ICP --> SA
  ICP --> SL
  ICP --> SC
  ICP --> SW
  ICP --> LS
  PS --> CE
  PS --> LO
  PS --> CC
  CS --> CE
  CS --> LO

  SA --> DE
  SL --> DE
  SC --> DE
  SW --> DE
  DE --> LS
  LS --> CE
  LS --> LO
  LS --> CC

  EI --> CE
  CE --> CM
  LO --> CM
  CC --> CM
  CM --> MC
  CM --> RC

  RC --> DP
  RC --> OH
  RC --> FM
  DP --> HP
  OH --> FM

  HP --> PS2
  PS2 --> CH
  PS2 --> RF
  CI2 --> CF
  CI2 --> IR

  CM --> AB
  CM --> CP
  CF --> IR
  RF --> KR
  CP --> KR
  AB --> KR
  IR --> ICP
  CI --> CI2
```

Machine-readable version: [`graph.json`](graph.json). Edges typed `feeds` and `refines` are feedback links — DAG resolvers should filter by `type == "depends_on"` to avoid cycles.

---

## Installation

Skills live flat at the repo root, so you point your agent at the repo and reference each skill by its directory name (e.g. `icp-definition`, not `intelligence/icp-definition`).

### Hermes Agent (recommended)

```bash
hermes skills tap add devangk003/gtm-agent-skills
hermes skills install gtm-agent-skills/icp-definition
hermes skills install gtm-agent-skills/lead-sourcing-apollo
# Or install everything:
hermes skills install gtm-agent-skills
```

### Claude Code

```bash
git clone https://github.com/devangk003/gtm-agent-skills.git ~/.crew-skills
# Symlink individual skills:
ln -s ~/.crew-skills/icp-definition /path/to/project/.claude/skills/icp-definition
# Or link the whole directory and let Claude Code discover all 32:
ln -s ~/.crew-skills /path/to/project/.claude/skills/gtm
```

### Factory Droid

```bash
cp -r ~/.crew-skills/* .factory/skills/        # project-level, all 32 skills
cp -r ~/.crew-skills/* ~/.factory/skills/       # personal-level
```

### Cursor / Windsurf

```bash
ln -s ~/.crew-skills /path/to/project/.cursor/skills/gtm
# Reference in .cursorrules: "You have GTM skills at .cursor/skills/gtm/"
```

### OpenClaw Agent

Clone the repo and point OpenClaw at the directory. Each SKILL.md uses the universal format (`name`, `description`, `tags`) that OpenClaw natively recognizes for discovery.

### OpenAI agents / Custom GPTs

Upload individual SKILL.md files as knowledge base documents. No special configuration needed.

### Any markdown-aware agent

Point your agent at the repo root. Flat YAML frontmatter under `metadata.hermes.*` is the universal standard. Skills reference `${HERMES_SKILL_DIR}/scripts/` and `${HERMES_SKILL_DIR}/references/` for progressive disclosure.

---

## SKILL.md Format (Hermes-conformant)

Every skill uses the Hermes Agent skill format:

```yaml
---
name: icp-definition
description: Define a tiered ICP with a 100-pt scorecard, role map, and anti-ICP boundary. Use when the user says "define our ICP", "tighten qualification", or shares won-deal lists.
version: 2.1.0
author: Crewm8
license: MIT
metadata:
  hermes:
    tags: [GTM, ICP, Segmentation, Qualification]
    related_skills: [market-research, positioning-strategy, lead-scoring]
    requires_tools: [terminal]      # required for skills that invoke scripts/
    config:
      - key: gtm.crm_url
        description: agentic-app CRM endpoint
        default: "http://localhost:4210"
      - key: gtm.crm_adapter
        description: "Which CRM adapter (agentic-app | csv | attio | none)"
        default: "agentic-app"
required_environment_variables:
  - name: AGENTIC_APP_TOKEN
    prompt: "agentic-app bearer token"
    required_for: "Pushing records to CRM"
---

# ICP Definition

Produce a tiered, scored, evidence-backed ICP an SDR can apply in 2 minutes.

## When to Use
- "Define our ICP" / "Who should we target?"
- Shares won-deal list and asks to tighten qualification

## Quick Reference
| Concept | Value |
|---|---|
| Scorecard weights | Pain 25 / Trigger 20 / WTP 20 / Reach 15 / TTV 10 / Strategic 10 |

## Procedure
1. Anchor in evidence.
2. ...
9. Push to CRM: `python ${HERMES_SKILL_DIR}/scripts/push_to_crm.py`

## Pitfalls
- Aspirational ICP. Won deals override stated ICP.

## Verification
- SDR can qualify a lead in 2 minutes from the one-pager.
```

Body sections in order: **When to Use → Quick Reference → Procedure → Pitfalls → Verification**. Depth moves to `references/`. Helper scripts to `scripts/`.

---

## Key Design Principles

- **Hermes-native frontmatter:** `metadata.hermes.tags`, `related_skills`, `requires_tools`, `config`, `required_environment_variables` — Hermes auto-discovers, auto-prompts for env vars, and conditionally activates based on `requires_tools`.
- **Progressive disclosure:** SKILL.md ≤120 lines with the common path first. `references/` loaded on demand — frameworks, worked examples, eval cases, CRM mapping. Saves context tokens.
- **Helper scripts in `scripts/`:** `${HERMES_SKILL_DIR}` token resolves to the absolute skill directory at runtime. Push-to-CRM, lead normalization, dedup, scoring — all executable via `python ${HERMES_SKILL_DIR}/scripts/push_to_crm.py`.
- **Pluggable CRM adapters:** Skills emit structured JSON; `crm-adapters/` handles the transport. Ship one adapter per CRM (`agentic-app`, `csv`, `attio`; HubSpot/Salesforce extensible). Select via `gtm.crm_adapter` config or `CRM_ADAPTER` env. The `attio` adapter upserts companies/people and attaches GTM context as notes — see `crm-adapters/attio/README.md`.
- **Three-mode degradation:** Tool-bound skills handle API mode, manual export mode, and BYO mode with graceful degradation.
- **Anti-fabrication provenance:** `[user-provided]` / `[verified: source]` / `[hypothetical]` / `[unverified — needs check]` tags on every named entity.
- **Machine-readable dependency graph:** `graph.json` enables agents to resolve "I need lead-scoring; what runs before it?" programmatically.
- **JSON Schema validation:** `schemas/lead.schema.json` validates every lead record before push.

---

## Skill Index

### Intelligence — Market Intelligence (6 skills)

| # | Skill | Description | Trigger phrases |
|---|-------|-------------|-----------------|
| 1 | [market-research](market-research/) | Size a target market via triangulated TAM/SAM/SOM | "market sizing", "what's our SAM" |
| 2 | [competitor-analysis](competitor-analysis/) | Map competitive landscape by tier | "battle cards", "who are we against" |
| 3 | [icp-definition](icp-definition/) | Define tiered ICP via 100-pt scorecard | "define our ICP", "tighten qualification" |
| 4 | [positioning-strategy](positioning-strategy/) | Define positioning via Dunford's 5-component framework | "positioning", "our value prop" |
| 5 | [channel-strategy](channel-strategy/) | Prioritize GTM channels via Bullseye Framework | "which channels first", "channel mix" |
| 6 | [competitive-intelligence](competitive-intelligence/) | Operationalize competitor monitoring with signal scoring | "track competitors", "set up alerts" |

### Lead Gen — Lead Generation (6 skills)

| # | Skill | Description | Requires |
|---|-------|-------------|----------|
| 7 | [lead-sourcing-apollo](lead-sourcing-apollo/) | Source B2B leads from Apollo | `APOLLO_API_KEY` |
| 8 | [lead-sourcing-linkedin](lead-sourcing-linkedin/) | Source leads via LinkedIn Sales Navigator | LI seat |
| 9 | [lead-sourcing-clay](lead-sourcing-clay/) | Source leads via Clay multi-source orchestration | Clay seat |
| 10 | [lead-sourcing-web](lead-sourcing-web/) | Source leads from open web | `SERP_API_KEY` |
| 11 | [data-enrichment](data-enrichment/) | Enrich leads with verified emails, phones, hooks | verifier API |
| 12 | [lead-scoring](lead-scoring/) | Score leads against ICP scorecard + BANT/CHAMP | — |

### Outreach — Outreach Execution (6 skills)

| # | Skill | Description |
|---|-------|-------------|
| 13 | [email-infrastructure-setup](email-infrastructure-setup/) | Set up outbound domains, SPF/DKIM/DMARC, warmup |
| 14 | [cold-email-sequence](cold-email-sequence/) | Write 5–7 touch email sequences using CCQ framework |
| 15 | [linkedin-outreach](linkedin-outreach/) | Execute LinkedIn outreach with ToS compliance |
| 16 | [cold-calling](cold-calling/) | Generate cold-call scripts with TCPA compliance |
| 17 | [campaign-management](campaign-management/) | Monitor active cadences with pause/slow-down decisions |
| 18 | [multi-channel-cadence](multi-channel-cadence/) | Compose 5–9 touches across channels into a cadence |

### Conversations — Sales Conversations (4 skills)

| # | Skill | Description |
|---|-------|-------------|
| 19 | [reply-classification](reply-classification/) | Classify inbound replies into 9 routing labels |
| 20 | [objection-handling-library](objection-handling-library/) | Match objections to 12-category library with response variants |
| 21 | [discovery-call-prep](discovery-call-prep/) | Produce 1-page founder/AE briefing |
| 22 | [follow-up-management](follow-up-management/) | Manage post-reply nurture and re-engagement |

### Pipeline — Pipeline Management (5 skills)

| # | Skill | Description |
|---|-------|-------------|
| 23 | [pipeline-stages](pipeline-stages/) | Move deals through 8-stage pipeline with MEDDPICC gates |
| 24 | [crm-hygiene](crm-hygiene/) | Maintain CRM data quality — dedup, normalization, stale flags |
| 25 | [handoff-protocol](handoff-protocol/) | Hand off SAL-eligible leads from SDR to AE |
| 26 | [conversation-intelligence](conversation-intelligence/) | Mine call transcripts for patterns and alerts |
| 27 | [revenue-forecasting](revenue-forecasting/) | Forecast 30/60/90 revenue with weighted-pipeline math |

### Analytics — Analytics & Optimization (5 skills)

| # | Skill | Description |
|---|-------|-------------|
| 28 | [ab-testing-messaging](ab-testing-messaging/) | Design and run A/B tests on messaging variables |
| 29 | [channel-performance](channel-performance/) | Analyze per-channel performance with marginal-CAC |
| 30 | [customer-feedback-analysis](customer-feedback-analysis/) | Analyze feedback from won deals, churn, reviews |
| 31 | [kpi-reporting](kpi-reporting/) | Produce weekly GTM KPI report with WoW deltas |
| 32 | [icp-refinement-loop](icp-refinement-loop/) | Refine ICP scorecard after ≥30 closed deals |

---

## Validation

`tests/run.sh` walks every skill directory at the repo root and checks: SKILL.md presence, YAML frontmatter shape (`name`, `description`, `version`, `author`, `license`, `tags`), required body sections (When to Use / Quick Reference / Procedure / Pitfalls / Verification), ≤120 line cap, `references/` and `scripts/` directories, and `scripts/push_to_crm.py` syntactic validity.

```bash
bash tests/run.sh
```

`tests/icp-definition/` ships an example fixture (`input.json` + `expected_artifacts.json`) for verifying ICP-definition output shape against a known-good run.

---

## License & Credits

- **License:** MIT — free to use, modify, and distribute
- **Built by:** [Crewm8](https://crewm8.ai)
- **Repository:** [github.com/devangk003/gtm-agent-skills](https://github.com/devangk003/gtm-agent-skills)
