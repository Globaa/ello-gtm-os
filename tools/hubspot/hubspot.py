"""Minimal HubSpot API helper.

Reads HUBSPOT_TOKEN (a service key) from the repo's .env and makes API calls.
Never prints the token.

Usage from the shell:
    python3 tools/hubspot/hubspot.py GET /account-info/v3/details
    python3 tools/hubspot/hubspot.py POST /crm/v3/objects/contacts/search '{"limit": 1}'

Usage from Python:
    from hubspot import call
    status, data = call("GET", "/crm/v3/properties/contacts/icp_fit")
"""

import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://api.hubapi.com"
ENV_PATH = os.path.join(os.path.dirname(__file__), "..", "..", ".env")


def _token():
    token = os.environ.get("HUBSPOT_TOKEN")
    if token:
        return token
    with open(ENV_PATH) as f:
        for line in f:
            line = line.strip()
            if line.startswith("HUBSPOT_TOKEN="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("HUBSPOT_TOKEN not found in environment or .env")


def call(method, path, body=None):
    """Return (status_code, parsed_json_or_text). Does not raise on HTTP errors."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE_URL + path, data=data, method=method)
    req.add_header("Authorization", "Bearer " + _token())
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            status, raw = resp.status, resp.read().decode()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read().decode()
    try:
        return status, json.loads(raw) if raw else None
    except json.JSONDecodeError:
        return status, raw


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    method, path = sys.argv[1].upper(), sys.argv[2]
    body = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    status, result = call(method, path, body)
    print(json.dumps({"status": status, "result": result}, indent=2))
    sys.exit(0 if status < 400 else 1)
