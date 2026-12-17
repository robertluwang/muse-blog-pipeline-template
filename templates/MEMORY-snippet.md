# Memory entries worth saving (sample)

Ask Muse to remember these, adapted to your repos. Durable facts only; no tokens, ever.

- Blog pipeline: tech blog YOUR_TECH_REPO and personal blog YOUR_PERSONAL_REPO are Hugo sites on GitHub Pages, cloned under `~/pdata/github/`. Posts are page bundles scaffolded by `scripts/new-post.sh`, validated by `scripts/check-posts.sh`, banners fitted to 1200x630 by `scripts/fit-banner.py`.
- Writing: one human-writing skill for both blogs. Banners: tech-blog-visual for the tech blog, personal-blog-visual for the personal blog, never swapped. The muse-blog-pipeline skill holds the order of operations.
- GitHub access: fine-grained PAT scoped to the two blog repos only, Contents read/write, stored in the Secure Vault as `custom.github`. `gh` is deliberately logged out. `git push` from the Muse VM cannot authenticate (Bearer surrogate vs Basic auth); writes go through the Git Data API helper `gh_api_push.py`.
- Publishing gate: Muse commits drafts only. Publish only when I explicitly say publish, then verify live page, og:image, homepage, and paragraph count.
- Token expiry: PAT expires on YYYY-MM-DD. Renewal means a new token entered through the Secure Vault and a scope re-check including the 404 control-repo test.
