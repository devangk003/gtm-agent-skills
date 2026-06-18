#!/usr/bin/env python3
"""Attio CRM adapter — push canonical GTM records into an Attio workspace.

Reads a JSON array of records from stdin (or via push()) and upserts them into
Attio's standard objects using the v2 REST API:

    entity_type "company"     -> assert Companies record (match on domains)
    entity_type "person"      -> assert People record (match on email_addresses)
    entity_type "interaction" -> Note attached to the related company/person

Only Attio's *default* attributes are written (name, domains, description for
companies; name, email_addresses, job_title for people). All the GTM metadata
(score, priority, tier, tags, signals, relevance, personalization hooks, source)
is written into an attached Note, so nothing is lost and NO call fails because a
custom attribute does not exist yet. If you later create custom attributes in
Attio, map them in CUSTOM_ATTR_MAP below to write them as real, filterable fields.

Auth (Attio):
    1. In Attio: Settings -> Developers -> Create an access token (or app).
    2. Grant scopes: record_permission:read-write, object_configuration:read,
       and note:read-write (for interaction notes).
    3. export ATTIO_API_KEY="..."   (ATTIO_ACCESS_TOKEN also accepted)

Environment:
    ATTIO_API_KEY / ATTIO_ACCESS_TOKEN  — required (bearer token)
    ATTIO_API_BASE                      — default https://api.attio.com/v2
    ATTIO_WRITE_NOTES                   — "false" to skip GTM-metadata notes
    ATTIO_PERSON_COMPANY_ATTR           — slug of a People->Companies reference
                                          attribute to link people to their
                                          company (e.g. "company"). Unset = skip
                                          linking (safe default for new workspaces).

Usage:
    cat records.json | python push.py
    cat records.json | python push.py --dry-run    # print payloads, send nothing
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

API_BASE = os.environ.get("ATTIO_API_BASE", "https://api.attio.com/v2").rstrip("/")

# Optional: map GTM push-record fields -> slugs of CUSTOM attributes you have
# created in Attio. Anything not mapped here is written into the attached Note
# instead, so the adapter never fails on a missing attribute. Example:
#   CUSTOM_ATTR_MAP = {"score": "lead_score", "priority": "priority",
#                      "icp_tier": "icp_tier"}
CUSTOM_ATTR_MAP: dict[str, str] = {}

# GTM fields summarized into the attached Note (when present on the record).
NOTE_FIELDS = [
    ("icp_tier", "ICP tier"),
    ("icp_score", "ICP score"),
    ("score", "Score"),
    ("priority", "Priority"),
    ("tags", "Tags"),
    ("personalization_hook", "Personalization hook"),
    ("relevance", "Relevance"),
    ("title_normalized", "Title"),
    ("seniority", "Seniority"),
    ("company_funding_stage", "Funding stage"),
    ("source", "Source"),
]


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _get(rec: dict, *keys, default=None):
    """First non-empty value among the given keys (handles snake_case + camelCase)."""
    for k in keys:
        v = rec.get(k)
        if v not in (None, "", [], {}):
            return v
    return default


def _apex(domain) -> str:
    """Normalize a URL/domain to an apex domain (strip protocol, path, www)."""
    if not domain:
        return ""
    d = str(domain).lower().strip()
    d = re.sub(r"^https?://", "", d)
    d = d.split("/")[0]
    d = re.sub(r"^www\.", "", d)
    return d


def _token() -> str:
    return os.environ.get("ATTIO_API_KEY") or os.environ.get("ATTIO_ACCESS_TOKEN") or ""


class AttioError(Exception):
    pass


def _api(method: str, path: str, token: str, payload: dict | None = None, dry_run: bool = False):
    """Call the Attio API. Returns parsed JSON dict. Raises AttioError on failure."""
    url = f"{API_BASE}{path}"
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    if dry_run:
        print(f"[dry-run] {method} {url}\n{json.dumps(payload, indent=2) if payload else ''}",
              file=sys.stderr)
        # Return a deterministic fake id so downstream note/link logic can run.
        return {"data": {"id": {"record_id": "dry-run-id"}}}
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise AttioError(f"HTTP {e.code} {method} {path}: {detail}") from None
    except urllib.error.URLError as e:
        raise AttioError(f"Network error {method} {path}: {e}") from None


def _record_id(resp: dict) -> str:
    """Extract record_id from an assert/create response."""
    try:
        return resp["data"]["id"]["record_id"]
    except (KeyError, TypeError):
        return ""


# --------------------------------------------------------------------------- #
# Field mapping
# --------------------------------------------------------------------------- #
def _person_name(rec: dict) -> list[dict]:
    first = _get(rec, "contact_first_name", "contactFirstName", default="")
    last = _get(rec, "contact_last_name", "contactLastName", default="")
    full = _get(rec, "contact_name", "contactName", "name", default="")
    if not full and (first or last):
        full = f"{first} {last}".strip()
    if full and not (first or last):
        parts = full.split()
        first = parts[0]
        last = " ".join(parts[1:]) if len(parts) > 1 else ""
    return [{"first_name": first or "", "last_name": last or "", "full_name": full or ""}]


def _custom_values(rec: dict) -> dict:
    """Map GTM fields to user-configured custom Attio attribute slugs."""
    out = {}
    for field, slug in CUSTOM_ATTR_MAP.items():
        val = rec.get(field)
        if val not in (None, "", [], {}):
            out[slug] = val if isinstance(val, list) else str(val)
    return out


def _note_body(rec: dict) -> str:
    lines = []
    for field, label in NOTE_FIELDS:
        val = _get(rec, field)
        if val in (None, "", [], {}):
            continue
        if field == "tags" and isinstance(val, list):
            val = " ".join(val)
        lines.append(f"{label}: {val}")
    signals = rec.get("signals")
    if isinstance(signals, list) and signals:
        for s in signals[:5]:
            if isinstance(s, dict):
                lines.append(
                    f"Signal: [{s.get('strength', '?')}] {s.get('type', '')} "
                    f"({s.get('source', '')}, {s.get('date', '')}) {s.get('detail', '')}".strip()
                )
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Object writers
# --------------------------------------------------------------------------- #
def upsert_company(rec: dict, token: str, cache: dict, dry_run: bool) -> str:
    name = _get(rec, "company", "companyName", "name")
    domain = _apex(_get(rec, "company_domain", "website", "company_website", "companyWebsite"))
    desc = _get(rec, "company_industry_normalized", "industry", "description")

    values: dict = {}
    if name:
        values["name"] = name
    if domain:
        values["domains"] = [domain]
    if desc:
        values["description"] = desc
    values.update(_custom_values(rec))
    if not values:
        raise AttioError("company record has no usable fields")

    if domain:
        resp = _api("PUT", "/objects/companies/records?matching_attribute=domains",
                    token, {"data": {"values": values}}, dry_run)
    else:
        resp = _api("POST", "/objects/companies/records",
                    token, {"data": {"values": values}}, dry_run)
    rid = _record_id(resp)
    if domain and rid:
        cache["company"][domain] = rid
    return rid


def upsert_person(rec: dict, token: str, cache: dict, dry_run: bool) -> str:
    email = _get(rec, "email", "contactEmail")
    title = _get(rec, "title_normalized", "contactTitle", "title_raw", "title")

    values: dict = {"name": _person_name(rec)}
    if email:
        values["email_addresses"] = [email]
    if title:
        values["job_title"] = title

    # Optional: link person -> company via a reference attribute slug the user owns.
    link_slug = os.environ.get("ATTIO_PERSON_COMPANY_ATTR")
    if link_slug:
        domain = _apex(_get(rec, "company_domain", "website"))
        company_id = cache["company"].get(domain)
        if company_id and company_id != "dry-run-id":
            values[link_slug] = [{"target_object": "companies", "target_record_id": company_id}]

    values.update(_custom_values(rec))

    if email:
        resp = _api("PUT", "/objects/people/records?matching_attribute=email_addresses",
                    token, {"data": {"values": values}}, dry_run)
    else:
        resp = _api("POST", "/objects/people/records",
                    token, {"data": {"values": values}}, dry_run)
    rid = _record_id(resp)
    if email and rid:
        cache["person"][email] = rid
    return rid


def add_note(parent_object: str, parent_record_id: str, title: str, content: str,
             token: str, dry_run: bool) -> None:
    if not content or not parent_record_id or parent_record_id == "dry-run-id" and not dry_run:
        return
    payload = {
        "data": {
            "parent_object": parent_object,
            "parent_record_id": parent_record_id,
            "title": title[:200] if title else "GTM",
            "format": "plaintext",
            "content": content,
        }
    }
    _api("POST", "/notes", token, payload, dry_run)


def _query_id(object_slug: str, attr: str, value, token: str) -> str:
    """Best-effort lookup of an existing record id by an attribute value."""
    try:
        resp = _api("POST", f"/objects/{object_slug}/records/query",
                    token, {"filter": {attr: value}, "limit": 1}, dry_run=False)
        data = resp.get("data") or []
        if data:
            return _record_id({"data": data[0]})
    except AttioError:
        return ""
    return ""


def resolve_parent(rec: dict, token: str, cache: dict) -> tuple[str, str] | None:
    """Find the company/person a note should attach to."""
    email = _get(rec, "email", "contactEmail")
    if email:
        if email in cache["person"]:
            return "people", cache["person"][email]
        rid = _query_id("people", "email_addresses", email, token)
        if rid:
            return "people", rid
    domain = _apex(_get(rec, "company_domain", "website"))
    if domain:
        if domain in cache["company"]:
            return "companies", cache["company"][domain]
        rid = _query_id("companies", "domains", domain, token)
        if rid:
            return "companies", rid
    return None


def push_interaction(rec: dict, token: str, cache: dict, dry_run: bool) -> str:
    parent = resolve_parent(rec, token, cache)
    if not parent:
        return "skipped (no resolvable company/person parent)"
    obj, rid = parent
    itype = _get(rec, "type", default="note")
    title = f"GTM {itype}: {_get(rec, 'source', default='skill')}"
    content = _get(rec, "relevance", "detail", "content", "note", default="") or _note_body(rec)
    add_note(obj, rid, title, str(content), token, dry_run)
    return f"note on {obj}/{rid}"


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #
_ORDER = {"company": 0, "person": 1, "interaction": 2}


def push(records: list[dict], dry_run: bool = False) -> dict:
    token = _token()
    if not token and not dry_run:
        return {"status": "error", "message":
                "ATTIO_API_KEY (or ATTIO_ACCESS_TOKEN) not set"}

    write_notes = os.environ.get("ATTIO_WRITE_NOTES", "true").lower() != "false"
    cache = {"company": {}, "person": {}}
    results = {"companies": 0, "people": 0, "interactions": 0, "errors": []}

    # Companies first, then people, then interactions, so the parent cache is warm.
    ordered = sorted(records, key=lambda r: _ORDER.get(r.get("entity_type", "interaction"), 3))

    for rec in ordered:
        etype = rec.get("entity_type", "interaction")
        label = _get(rec, "company", "contact_name", "contactName", default="(unnamed)")
        try:
            if etype == "company":
                rid = upsert_company(rec, token, cache, dry_run)
                results["companies"] += 1
                if write_notes:
                    note = _note_body(rec)
                    if note:
                        add_note("companies", rid, f"GTM context: {label}", note, token, dry_run)
            elif etype == "person":
                rid = upsert_person(rec, token, cache, dry_run)
                results["people"] += 1
                if write_notes:
                    note = _note_body(rec)
                    if note and rid:
                        add_note("people", rid, f"GTM context: {label}", note, token, dry_run)
            elif etype == "interaction":
                push_interaction(rec, token, cache, dry_run)
                results["interactions"] += 1
            else:
                results["errors"].append({"record": label, "error": f"unknown entity_type '{etype}'"})
        except AttioError as e:
            results["errors"].append({"record": label, "entity_type": etype, "error": str(e)})

    return results


def main():
    parser = argparse.ArgumentParser(description="Push GTM records to Attio")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the API calls that would be made; send nothing.")
    args = parser.parse_args()

    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON on stdin: {e}", file=sys.stderr)
        sys.exit(1)
    if isinstance(data, dict):
        data = [data]
    for rec in data:
        rec.setdefault("entity_type", "interaction")

    result = push(data, dry_run=args.dry_run)
    print(json.dumps(result, indent=2))
    if result.get("errors") or result.get("status") == "error":
        sys.exit(1)


if __name__ == "__main__":
    main()
