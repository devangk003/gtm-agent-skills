# Browser-Use Flow (No Sales Navigator)

This path exists for users without a Sales Nav seat or who prefer manual control. Lower throughput than Sales Nav, but no seat required.

## Step-by-step

1. **Open LinkedIn in a browser session** via the browser tool/MCP. Do not preload any saved cookies that aren't the user's own.
2. **Prompt the user to log in manually.** Never handle credentials in any form. Never request password, email, OTP, security questions, or session cookies from the user. Wait for the user to confirm "logged in" before proceeding.
3. **Confirm the search criteria.** Re-state titles, seniority, function, geography, and trigger filters; ask the user to approve before driving the browser.
4. **Drive search/scroll/extract through browser automation.** Use the LinkedIn search UI (not Sales Nav). Throttle requests to mimic human behavior — random 3–8 second delays, no parallel tabs, no aggressive scroll.
5. **Capture only public-profile content.** Name, headline, current company, public posts. Do not open private messages, do not export connections, do not pull email from contact-info modal without explicit per-record user consent.
6. **Normalize each captured profile to the canonical Lead schema.** Set `source = linkedin-browser-use`. Stamp `provenance_<field>` with the LinkedIn URL.
7. **Stop at the agreed batch cap** (default ≤50 profiles/day per the ToS gate). Push to CRM via `${HERMES_SKILL_DIR}/scripts/push_to_crm.py`.

## ToS warning + explicit confirmation gate

Before scraping at volume, surface this prompt to the user:

> LinkedIn ToS prohibits automated scraping at volume. Confirm:
> - A) Proceed with throttled small-batch (≤50 profiles/day)
> - B) Cancel
> Acknowledge that you accept the ToS risk if proceeding.

Honor the user's choice on first response. If A, proceed and tag the run record `tos_acknowledged: true`. If B, halt and emit a partial-run summary.

## Safety rules

- Never store the user's LinkedIn credentials, cookies, or session tokens in any artifact.
- Never automate login. Login is always manual.
- If the browser returns a CAPTCHA or "unusual activity" page, stop immediately and tell the user — do not attempt to bypass.
- If the user asks for >50 profiles/day, re-prompt the ToS gate with the higher number and require fresh acknowledgment.
