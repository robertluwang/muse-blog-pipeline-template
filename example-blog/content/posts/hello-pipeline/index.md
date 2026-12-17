+++
date = '2026-01-01T09:00:00-05:00'
draft = true
title = 'Hello, Pipeline'
tags = ['meta', 'hugo']

[params.cover]
  image = "banner.png"
  alt = "Hello, Pipeline"
  relative = true
+++

This is a demo draft. It shows the post bundle shape the pipeline produces: one folder per post, `index.md` plus `banner.png`, TOML front matter, and `draft = true` until a human says publish.

Paragraphs are separated by blank lines. Hugo folds single newlines into one paragraph, so this spacing is load-bearing, not cosmetic.

The cover params carry `relative = true`. Without it, the social card image resolves against the site root instead of this bundle, and shared links render with no banner while the page itself looks fine.

Delete this post once your own first draft exists. Or keep it as the smoke test: ask Muse to scaffold a real post next to it, run the validator with the draft flag flipped off, and push the draft through the GitHub API.
