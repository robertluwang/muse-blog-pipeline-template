# Bootstrap prompts

Copy-paste prompts for setting this up with Muse. Fill in your own values first.

## Full setup on a fresh Muse account

```text
Clone https://github.com/YOUR_USERNAME/muse-blog-pipeline-template into
~/pdata/github/ and read its README.md and SETUP.md. Then set up my blog
pipeline from it:

1. Install the four skills from skills/ into my Muse custom skills,
   adapting placeholders to my repos: tech blog YOUR_TECH_REPO, personal
   blog YOUR_PERSONAL_REPO, clones under ~/pdata/github/.
2. Clone both blog repos into ~/pdata/github/.
3. Set up a custom GitHub connector using connector/custom-github/ in the
   template. I will enter a fine-grained PAT scoped to only those two
   repos, contents read/write, through the Secure Vault. Never ask me to
   paste it in chat. Keep gh logged out.
4. Verify the token scope with gh_pat_check.py, including that a private
   repo I did not select returns 404.
5. Merge templates/AGENTS.md into my AGENTS.md and remember the facts in
   templates/MEMORY-snippet.md, adapted to my repos.
6. Scaffold one demo draft post in the tech blog, generate and audit a
   banner, fit it to 1200x630, run check-posts.sh with draft flipped off
   and back on, and push the draft through the GitHub API helper.

Report each step with evidence: file paths, check output, commit hash.
Do not publish anything until I say publish.
```

## Writing a post (after setup)

```text
Write a tech blog post about TOPIC for YOUR_TECH_REPO using the
muse-blog-pipeline skill. Draft only, push the draft, and show me the
banner and the check-posts result. I will say when to publish.
```

```text
Write a personal blog post from these notes for YOUR_PERSONAL_REPO using
the muse-blog-pipeline skill: NOTES. Draft only.
```

## Publishing

```text
Publish it now, then verify the live page, og:image, homepage listing,
and paragraph count.
```
