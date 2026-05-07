# Lead CSV Schema (lead-sourcing-linkedin)

UTF-8, RFC 4180. Identical column set across all lead-sourcing skills.

## Columns

| Column | Notes |
|---|---|
| `lead_id` | Stable per-run UUID |
| `contact_name` | Full name |
| `contact_title_raw` | As shown on LinkedIn |
| `contact_title_normalized` | Mapped to ICP role taxonomy |
| `contact_seniority` | IC / Manager / Director / VP / C-suite |
| `contact_function` | Eng / Sales / Marketing / Ops / Finance / etc. |
| `contact_linkedin_url` | Canonical `/in/<handle>`, no tracking params — primary dedup key |
| `contact_email_primary` | Often empty from this skill; data-enrichment fills |
| `contact_email_status` | `verified` / `unverified` / `risky` / `invalid` / empty |
| `contact_phone_primary` | Often empty from this skill |
| `contact_phone_status` | `mobile` / `landline` / `dnc` / `unverified` / empty |
| `company_name` | |
| `company_domain` | |
| `company_industry` | |
| `company_size_employees` | |
| `company_size_band` | 1–10 / 11–50 / 51–200 / 201–1k / 1k–5k / 5k+ |
| `company_location` | City, region, country |
| `company_tech_stack` | Pipe-delimited; mark `[UNVERIFIED]` if inferred |
| `signals` | JSON: `[{type, value, observed_at, source_url}]` |
| `personalization_hook` | Permalink + verbatim text OR null |
| `source` | `linkedin-sales-nav` OR `linkedin-browser-use` |
| `source_query` | Sales Nav URL or browser-use search criteria |
| `source_run_id` | Per-run UUID |
| `freshness_date` | ISO-8601 of capture |
| `provenance_<field>` | Per-derived-field source URL or tag (e.g. `provenance_company_tech_stack`) |

## Confidence tagging

For derived fields, append `[H/M/L][Sn]` inline in the value or in `provenance_<field>`:
- `[H]` — verified primary source (LinkedIn first-party, company website)
- `[M]` — single secondary source (third-party DB, news article)
- `[L]` — inferred (pattern guess, similar-company extrapolation)
