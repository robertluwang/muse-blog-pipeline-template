# Muse Blog Pipeline Template

A starter template for running one or two Hugo blogs with [Muse](https://muse.ai) as the writing and publishing assistant, with least-privilege GitHub access and a human publish gate.

This repo contains no one's actual blog. It contains the machinery: four Muse skills, a narrow GitHub connector with two helper scripts, a minimal demo Hugo blog skeleton, and the setup instructions a fresh Muse account needs to rebuild the whole arrangement in one sitting.

## Quick start

Open Muse and paste this, filling in your own values:

```text
Clone https://github.com/YOUR_USERNAME/muse-blog-pipeline-template into
~/pdata/github/ and read its README.md and SETUP.md. Then set up my blog
pipeline from it: install the four skills from skills/ into my Muse
custom skills, install the GitHub connector helpers from connector/,
clone my blog repos (tech: YOUR_TECH_REPO, personal: YOUR_PERSONAL_REPO)
into ~/pdata/github/, and walk me through creating a fine-grained GitHub
PAT scoped to only those repos, entered through the Secure Vault, never
pasted in chat. Verify the token scope, including that an unselected
private repo returns 404. Finish by scaffolding one demo draft post and
running the validator. Do not publish anything until I say publish.
```

Muse does the file work. You do two things only a human should do: create the GitHub token, and say "publish" when a draft is ready.

## How it works

```text
you: "write a post about X"        (or a link, a repo, rough notes)
  -> Muse pulls the blog repo and scaffolds a draft bundle
  -> human-writing skill drafts the body (first person, fact-checked)
  -> visual skill generates a banner; Muse audits its small print
  -> fit-banner.py normalises it to 1200x630
  -> check-posts.sh validates with draft flipped off, then back on
  -> draft commit pushed through the GitHub API
you: "publish"
  -> draft flag flipped, pushed, live page + og:image verified
```

## What's in here

| Path | What it is |
|---|---|
| `SETUP.md` | The full from-scratch setup, step by step, with the reasons |
| `BOOTSTRAP-PROMPT.md` | Copy-paste prompts for a fresh Muse account |
| `CONFIG.example.yaml` | The five values that personalise the template |
| `skills/human-writing/` | One writing skill for both blogs |
| `skills/tech-blog-visual/` | Banner style for the tech blog |
| `skills/personal-blog-visual/` | Banner style for the personal blog |
| `skills/muse-blog-pipeline/` | The conductor: order of operations and guardrails |
| `connector/custom-github/` | Connector doc + `gh_api_push.py` + `gh_pat_check.py` |
| `example-blog/` | Minimal Hugo skeleton: scripts, config, CI, one demo post |
| `templates/AGENTS.md` | Sample operating conventions for Muse |
| `templates/MEMORY-snippet.md` | Sample memory entries worth saving |

## Design choices worth keeping

- **Least privilege.** The GitHub credential is a fine-grained PAT scoped to the blog repos only, contents read/write, stored in Muse's Secure Vault. Muse never sees the raw token.
- **Drafts by default.** Every post is committed as `draft = true`. Publishing is a separate, explicit instruction from you.
- **Conventions live in the repos.** Scaffolding, validation, and banner fitting are scripts in the blog repo, so any tool (or any Muse account) inherits the same rules by cloning.
- **Verify the live page.** A push is not done until the page, its social card image, and the homepage listing check out.

## Requirements

- A Muse account
- One or two Hugo blog repos on GitHub (or start from `example-blog/`)
- GitHub Pages or another static host that deploys on push to `main`

## License

MIT. Copy it, change the voice rules and banner styles to your own, and share your version.
