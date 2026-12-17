# AGENTS.md (sample)

Operating conventions for Muse in this workspace. Merge into `~/AGENTS.md` and adapt. This file is about how work gets done here, not about the user.

## Blog pipeline

- Blog work goes through the `muse-blog-pipeline` skill: pull first, scaffold with the repo's `scripts/new-post.sh`, write with the human-writing skill, audit banner small print, run `check-posts.sh` as draft and fully checked, push only via the GitHub API helper, publish only on the user's explicit word, verify the live page and og:image.
- One writing skill for both blogs. Two banner skills, chosen by blog, never swapped.
- `gh` stays logged out. The only GitHub credential is the fine-grained vault PAT scoped to the blog repos. Never propose an account-wide token, never ask for a token in chat.
- `git push` from this VM does not authenticate. Writes go through `gh_api_push.py`; after pushing, `git fetch origin && git reset --hard origin/main`.
- Public-repo reads prove nothing about write access.
- Hugo bodies need blank lines between paragraphs. `check-posts.sh` does not catch missing blank lines; count paragraphs in the source and compare with the live page.

## General

- Verify before claiming: a task is done when the remote ref, live page, or test output says so, not when a command starts.
- When a lesson is learned the hard way, add one line here or to the relevant skill so it cannot repeat quietly.
- Keep secrets in the Secure Vault. Never write tokens into files, memory, or chat.
