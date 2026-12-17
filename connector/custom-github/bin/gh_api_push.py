#!/usr/bin/env python3
"""Commit local files to a GitHub repo via the Git Data API using the stored PAT.

Why this exists: the vault surrogate is exchanged only on Bearer-header API
requests. git-over-HTTPS sends credentials as Basic auth, which is NOT
exchanged, so `git push` with a surrogate credential helper fails with
GitHub's "Invalid username or token" even when the PAT is valid. Public-repo
reads work anonymously and prove nothing about auth. This script is the
working write path for the PAT-scoped blog repos.

Usage:
  gh_api_push.py --owner YOUR_USERNAME --repo YOUR_TECH_REPO \
      --message "new post - x" --local-root /path/to/clone \
      --file content/posts/x/index.md --file content/posts/x/banner.png

It reads the current heads/main, creates blobs for the given files (paths
are repo-relative; bytes are read from --local-root/<path>), builds a tree
on top of the current tree, commits, and fast-forwards main. It does not
delete files and does not force-push.
"""
import argparse
import base64
import json
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

CRED = "custom.github"
HOSTS = ["api.github.com", "github.com"]


def call(method, url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "muse-github-skill",
        "Content-Type": "application/json",
    })
    add_surrogate_to_request(req, CRED, allowed_hosts=HOSTS)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return read_json_response(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP {e.code} on {method} {url}: {body[:500]}", file=sys.stderr)
        raise SystemExit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--branch", default="main")
    ap.add_argument("--message", required=True)
    ap.add_argument("--local-root", required=True)
    ap.add_argument("--file", action="append", required=True, dest="files")
    args = ap.parse_args()

    api = f"https://api.github.com/repos/{args.owner}/{args.repo}"
    ref = call("GET", f"{api}/git/ref/heads/{args.branch}")
    base_sha = ref["object"]["sha"]
    base_tree = call("GET", f"{api}/git/commits/{base_sha}")["tree"]["sha"]

    entries = []
    for rel in args.files:
        with open(f"{args.local_root}/{rel}", "rb") as fh:
            raw = fh.read()
        try:
            payload = {"content": raw.decode("utf-8"), "encoding": "utf-8"}
        except UnicodeDecodeError:
            payload = {"content": base64.b64encode(raw).decode(), "encoding": "base64"}
        blob = call("POST", f"{api}/git/blobs", payload)
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print(f"blob {rel}: {blob['sha']}")

    tree = call("POST", f"{api}/git/trees", {"base_tree": base_tree, "tree": entries})
    commit = call("POST", f"{api}/git/commits", {
        "message": args.message, "tree": tree["sha"], "parents": [base_sha],
    })
    print("commit:", commit["sha"])
    ref = call("PATCH", f"{api}/git/refs/heads/{args.branch}", {"sha": commit["sha"], "force": False})
    print(f"{args.branch} now:", ref["object"]["sha"])


if __name__ == "__main__":
    main()
