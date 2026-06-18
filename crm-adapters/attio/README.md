# Attio CRM Adapter

Pushes the GTM skills' canonical records (`company` / `person` / `interaction`)
into an [Attio](https://attio.com) workspace via the **Attio v2 REST API**.

New to Attio? You only need an API key and two minutes — follow the steps below.

---

## What it does

| GTM record (`entity_type`) | Attio destination | Match key (upsert) |
|---|---|---|
| `company` | **Companies** object | `domains` |
| `person` | **People** object | `email_addresses` |
| `interaction` | **Note** attached to the related company/person | resolved by email → person, else domain → company |

It writes only Attio's **default attributes** — companies: `name`, `domains`,
`description`; people: `name`, `email_addresses`, `job_title`. All the GTM
metadata (score, priority, ICP tier, tags, signals, personalization hook,
relevance, source) is written into an attached **Note**. This means **no API
call fails because a custom attribute doesn't exist** — it works on a brand-new,
default Attio workspace out of the box.

Upserts are idempotent: re-running updates the same company (by domain) and
person (by email) instead of creating duplicates.

---

## 1. Get an Attio API key

1. In Attio: **Settings → Developers → Create an access token** (or build an
   internal app and copy its token).
2. Grant these scopes:
   - `record_permission:read-write`
   - `object_configuration:read`
   - `note:read-write`
3. Copy the token (starts with a long random string).

## 2. Set environment variables

```bash
export ATTIO_API_KEY="your_attio_token_here"
# optional:
export ATTIO_WRITE_NOTES=true            # set "false" to skip GTM-metadata notes
export CRM_ADAPTER=attio                  # makes the lead-gen skills route here
```

## 3. Push records

Pipe a JSON array of records to the adapter:

```bash
cat records.json | python crm-adapters/attio/push.py

# preview the exact API calls without sending anything:
cat records.json | python crm-adapters/attio/push.py --dry-run
```

From the lead-gen skills (`lead-sourcing-*`, `data-enrichment`, `lead-scoring`),
just set `CRM_ADAPTER=attio` (or pass `--adapter attio`) and their
`scripts/push_to_crm.py` will route to this adapter automatically.

---

## Making GTM fields real, filterable Attio attributes (optional)

By default, GTM metadata lives in Notes. To turn specific fields into native
Attio attributes you can filter and sort on:

1. In Attio, create custom attributes on the Companies/People objects
   (e.g. a Number `Lead score`, a Select `Priority`, a Select `ICP tier`) and
   note each one's **slug**.
2. Edit `CUSTOM_ATTR_MAP` near the top of [`push.py`](push.py):
   ```python
   CUSTOM_ATTR_MAP = {
       "score":    "lead_score",
       "priority": "priority",
       "icp_tier": "icp_tier",
   }
   ```
   Mapped fields are written as real attributes; everything else still goes to
   the Note. (Select attributes must have the option values pre-created in
   Attio, or that single write will be rejected.)

### Linking people to their company

To attach each person to their company record, set the slug of a People→Companies
reference attribute:

```bash
export ATTIO_PERSON_COMPANY_ATTR=company   # the slug of your reference attribute
```

Left unset (default), people are created without a company link — safe for any
workspace.

---

## Configuration reference

| Variable | Default | Purpose |
|---|---|---|
| `ATTIO_API_KEY` / `ATTIO_ACCESS_TOKEN` | — | Bearer token (required) |
| `ATTIO_API_BASE` | `https://api.attio.com/v2` | API base URL |
| `ATTIO_WRITE_NOTES` | `true` | Write GTM-metadata notes (`false` to skip) |
| `ATTIO_PERSON_COMPANY_ATTR` | unset | Slug of People→Companies reference attr for linking |

No third-party packages required — uses only the Python standard library.

---

## Alternative: let an Attio-connected agent do the writes (MCP)

Attio ships an official **MCP server** (<https://docs.attio.com/mcp/overview>)
that connects Attio to MCP clients like Claude. If your agent is already
connected to Attio over MCP, you don't need this adapter for writes — run the
skills with `--adapter none` (or `csv`) so they just emit records, then let the
agent create/update records through its Attio MCP tools. Use **this adapter** when
you want a deterministic, scriptable, no-LLM-in-the-loop push (batch jobs, cron,
pipelines).
