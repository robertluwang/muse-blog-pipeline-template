#!/usr/bin/env python3
"""Check what the stored fine-grained GitHub PAT (custom.github) can access.

Uses the dynamic-credential surrogate helper: the request carries an
hsurr:* surrogate, replaced by authd/Sentinel with the real token on egress.
The real token is never visible to this script.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

CREDENTIAL = "custom.github"
ALLOWED_HOSTS = ["api.github.com", "github.com"]
BASE = "https://api.github.com"


def get(path):
    req = urllib.request.Request(
        BASE + path,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "muse-github-skill",
        },
    )
    add_surrogate_to_request(req, CREDENTIAL, allowed_hosts=ALLOWED_HOSTS)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, read_json_response(resp), dict(resp.headers)
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode("utf-8"))
        except Exception:
            body = {}
        return e.code, body, dict(e.headers or {})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repos", nargs="+", required=True)
    ap.add_argument("--control-private", default=None,
                    help="A private repo NOT selected for the token; expect 404.")
    args = ap.parse_args()

    out = {}

    status, user, _ = get("/user")
    out["user"] = {"status": status, "login": user.get("login")}

    repos = {}
    for name in args.repos + ([args.control_private] if args.control_private else []):
        status, body, headers = get(f"/repos/{args.owner}/{name}")
        entry = {"status": status}
        if status == 200:
            entry["visibility"] = body.get("visibility")
            entry["permissions"] = body.get("permissions")
        entry["x-oauth-scopes"] = headers.get("X-OAuth-Scopes")
        entry["x-accepted-permissions"] = headers.get("X-Accepted-GitHub-Permissions")
        repos[name] = entry
    out["repos"] = repos

    status, listing, _ = get("/user/repos?per_page=100&sort=full_name")
    if status == 200 and isinstance(listing, list):
        out["list_user_repos"] = {
            "status": status,
            "count": len(listing),
            "names": sorted(r.get("full_name") for r in listing),
        }
    else:
        out["list_user_repos"] = {"status": status}

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
