# Lead CSV Schema

Canonical Lead CSV columns (input/output, matches `schemas/lead.schema.json`). Identical across `lead-sourcing-apollo`, `lead-sourcing-clay`, and `lead-sourcing-web`.

## Columns

- `lead_id` (string, required)
- `contact_name`, `contact_first`, `contact_last` (strings; required at least name)
- `contact_title_raw`, `contact_title_normalized`, `contact_seniority`, `contact_function`
- `contact_linkedin_url`, `contact_email`, `contact_email_status`, `contact_phone`, `contact_phone_status`
- `company_name` (required), `company_domain` (required)
- `company_industry`, `company_size_band`, `company_size_exact`, `company_location`, `company_founded`, `company_revenue_band`, `company_funding_band`
- `company_tech_stack` (semicolon-separated)
- `signals` (JSON-encoded array of `{type, source, date, strength [H/M/L], evidence_url}`)
- `personalization_hook`, `trigger_events` (JSON-encoded array)
- `source` (apollo | clay | web), `source_query`, `source_run_id`, `freshness_date`
- `provenance_<field>` (provenance tag per derived field, e.g. `provenance_title`, `provenance_email`)

## Encoding

- UTF-8
- RFC 4180 quoting
- Comma delimiter
- Header row required
- Newline = `\n`
