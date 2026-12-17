# GitHub (custom, blog-scoped)

## Purpose

Use GitHub with the user-connected `custom.github` credential: a fine-grained personal access token scoped to the user's blog repos only, stored in Muse's Secure Vault. Only `hsurr:*` surrogates are ever handled here; the real token is never visible to Muse or to these scripts.

Install location: `~/workspace/custom-connectors/custom.github/`

Ready-made CLIs:

- `bin/gh_pat_check.py --owner YOUR_USERNAME --repos REPO1 REPO2 [--control-private PRIVATE_REPO]` — reports what the PAT can actually see: the authenticated user, per-repo status and permissions, and the repo listing. Run it after setup and after any scope edit. The control repo is a private repo NOT selected for the token; it must return 404.
- `bin/gh_api_push.py --owner YOUR_USERNAME --repo REPO --message "..." --local-root <clone> --file <repo-relative path> [--file ...]` — the working WRITE path. Commits local files to the repo's `main` via the Git Data API (blobs, tree, commit, ref update). It does not delete files and does not force-push.

## Why git push does not work from the Muse VM

The vault surrogate is exchanged for the real token only on Bearer-header API requests. Git over HTTPS sends credentials as Basic auth, which is never exchanged, so `git push` with a surrogate credential helper fails with GitHub's "Invalid username or token" even with a valid PAT. Reads of public repos succeed only because they are anonymous. Do not set up git credential helpers with the surrogate, and do not treat a successful public `git ls-remote` or fetch as proof of auth. After an API push, sync the local clone with `git fetch origin` and `git reset --hard origin/main`.

## Tooling

Python helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py` and call `add_surrogate_to_request(...)` before authenticated requests. They send only `hsurr:*` values, and only to `api.github.com` and `github.com`. JSON responses are read with `read_json_response(...)` from the same helper.

## Auth

The credential is entered by the user through the Secure Vault during custom connector setup. Never ask the user to paste a raw token in chat, set a secret environment variable, pass a secret flag, or write an auth file.

A 401 or 403 is a question about the request before it is a question about the token. Check that the credential was attached, that the token has not expired, and that the repo is inside the token's selected repositories. Only then reconnect through the Secure Vault flow to replace it.

Token scope to request from the user: fine-grained PAT, only the blog repos selected, Contents read/write. Add Workflows read/write only if Muse must edit CI files. Nothing else.

## Operating rules

1. Use this connector when the user asks for GitHub work on the blog repos.
2. Restrict authenticated requests to `api.github.com` and `github.com`.
3. Do not print, log, or persist raw credentials.
4. The `gh` CLI stays logged out on the VM. Do not run `gh auth login` or propose account-wide OAuth. GitHub access here goes through these helpers and the narrow PAT only.
5. Verify scope with `gh_pat_check.py` after setup, including the 404 control-repo check, before the first push.
