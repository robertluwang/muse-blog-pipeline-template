# Setup from scratch

This guide assumes your Hugo blog repos already exist (or you start one from `example-blog/`) and your Muse account is blank: no skills, no memory, no GitHub credential, no local clones. Everything below is written so you can either follow it yourself or hand this repo to Muse and let it do the file work.

Replace these placeholders throughout:

- `YOUR_USERNAME` — your GitHub username
- `YOUR_TECH_REPO` — tech blog repo, for example `tech-blog`
- `YOUR_PERSONAL_REPO` — personal blog repo, for example `life` (optional; one blog works too)

## 1. Clone the repos into a persistent workspace

Muse works on its own Linux machine with a persistent home directory. Keep clones in one predictable place:

```bash
mkdir -p ~/pdata/github
cd ~/pdata/github
git clone https://github.com/YOUR_USERNAME/muse-blog-pipeline-template.git
git clone https://github.com/YOUR_USERNAME/YOUR_TECH_REPO.git
git clone https://github.com/YOUR_USERNAME/YOUR_PERSONAL_REPO.git
```

Public repos clone with no credential. Remember that a successful clone, fetch, or pull proves nothing about write access, because anonymous reads of a public repo succeed with no token at all.

If you have no blog repo yet, copy `example-blog/` into a new repo, add a Hugo theme (the example config expects PaperMod), enable GitHub Pages with GitHub Actions as the source, and push. The scripts and CI in the example are the parts that matter.

Before writing any post, pull first. If you also edit the blog from your own devices, commits land outside Muse and can change site conventions. A draft written against a stale clone can quietly break current rules.

## 2. Install the four skills

A Muse skill is a saved playbook, a `SKILL.md` file under `~/workspace/custom-skills/` that Muse loads when a task matches it. Copy the four folders from `skills/` in this template into `~/workspace/custom-skills/`, or ask Muse to install them from the cloned template and adapt the placeholders to your repo names.

The division of labour:

- **human-writing** — one writing skill for both blogs. Voice rules: English only (change this if you write in another language), first person, 1,000 to 2,000 words, real commands and real numbers, and a red-line checklist applied before saving. A tech post and a personal post should sound like the same person.
- **tech-blog-visual** — banner style for the tech blog: near-black charcoal, cool blue and violet edge light, emerald accents, exact title large and readable.
- **personal-blog-visual** — banner style for the personal blog: minimalist sketchbook, Morandi earthy palette, crayon and gouache textures, wobbly lines.
- **muse-blog-pipeline** — the conductor. Order of operations and guardrails: pull, scaffold, write, audit banner, validate, push draft, publish only on your word, verify the live page.

Two banner skills, chosen by blog, never swapped. One writing skill, shared. That split is deliberate.

Edit the skills to your taste before first use, especially the writing voice and banner styles. Then run one post end to end and ask Muse to update `muse-blog-pipeline` with whatever went wrong. A pipeline skill corrected by a real run is worth more than one written from imagination.

## 3. Create a narrow GitHub credential

Muse needs to push commits. Give it the narrowest credential that works:

1. On github.com (web, not the mobile app): profile picture, Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.
2. Repository access: only select repositories — your blog repos, nothing else.
3. Permissions: Contents read and write. (Metadata read is added automatically. Add Workflows read/write only if Muse must edit CI files.)
4. Set an expiry you will actually notice, and note the renewal date somewhere.

Then ask Muse to set up a custom GitHub connector. Muse will give you a Secure Vault page; enter the token there. Never paste the token into chat. Muse never sees the raw value: helper scripts carry a surrogate placeholder, and the real token is swapped in only on approved requests to `api.github.com`.

Install the connector helpers from `connector/custom-github/` into `~/workspace/custom-connectors/custom.github/` (or let Muse do it during connector setup), then verify the scope:

```bash
python3 ~/workspace/custom-connectors/custom.github/bin/gh_pat_check.py \
  --owner YOUR_USERNAME \
  --repos YOUR_TECH_REPO YOUR_PERSONAL_REPO \
  --control-private SOME_PRIVATE_REPO_NOT_SELECTED
```

Expected result: both blog repos return 200 with push permission, and the control private repo returns 404. That negative test is the proof of least privilege. A token that can see everything also passes the positive tests.

Keep the `gh` CLI logged out on the Muse VM. A broad OAuth login defeats the point of the narrow token.

## 4. Push through the API, not git push

This is the least obvious part. The Secure Vault surrogate is exchanged for the real token only on Bearer-header API requests. Git over HTTPS sends credentials as Basic auth, which is never exchanged, so `git push` from the Muse VM fails with "Invalid username or token" even with a valid token. No credential helper fixes that.

The working write path is `gh_api_push.py`. It commits through the GitHub Git Data API: read the current `main` head, upload each file as a blob, build a tree, create a commit, fast-forward the branch. It does not delete files and does not force-push.

```bash
python3 ~/workspace/custom-connectors/custom.github/bin/gh_api_push.py \
  --owner YOUR_USERNAME --repo YOUR_TECH_REPO \
  --message "Draft: My Post Title" \
  --local-root ~/pdata/github/YOUR_TECH_REPO \
  --file content/posts/2026-01-01-my-post/index.md \
  --file content/posts/2026-01-01-my-post/banner.png
```

After an API push, sync the local clone so local and remote agree:

```bash
git fetch origin && git reset --hard origin/main
```

## 5. One post, end to end

1. **Pull** the target blog repo.
2. **Scaffold** with the repo script: `bash scripts/new-post.sh "Title" --slug short-slug --tags a,b,c`. This creates a post bundle with TOML front matter and `draft = true`. Keep `relative = true` in the cover params; without it the social card image resolves against the site root and shared links render with no banner, while the page itself looks fine.
3. **Write** the body under the human-writing rules. Separate paragraphs with blank lines; Hugo folds single newlines into one paragraph. Verify factual claims with live checks before they go in.
4. **Banner**: generate with the visual skill for that blog, then read the image back and audit every string and number in it. Image models invent small print. Regenerate or fix locally when anything is wrong. Install with `python3 scripts/fit-banner.py <image> content/posts/<bundle>/banner.png`, never a plain copy, so it lands at 1200x630 and the original is archived.
5. **Validate twice.** `bash scripts/check-posts.sh` lists drafts and skips them, so a passing run on a draft proves little. Flip `draft = false`, run the checker again so the post is fully validated, then flip back to `true`.
6. **Push the draft** through the API helper. Report the commit hash.
7. **Publish only on your word.** Flip `draft = false`, push again, then verify: post URL returns 200, og:image URL returns 200, post appears on the homepage, live paragraph count matches the source.

## 6. Save the conventions where Muse will find them

- Copy `templates/AGENTS.md` into Muse's `~/AGENTS.md` (merge, do not blindly overwrite) so operating conventions survive between conversations.
- Ask Muse to remember the durable facts in `templates/MEMORY-snippet.md`, adapted to your repos.
- When a run teaches a new lesson, add one line to the relevant skill. That is how the pipeline improves.

## Troubleshooting

- **"Invalid username or token" on git push** — expected from the Muse VM. Use the API helper.
- **API push returns 403** — check the token still exists, has not expired, and includes this repo. Reconnect through the Secure Vault flow; do not paste a token in chat.
- **Social card has no image** — check `relative = true` in the cover params and that the banner file exists in the bundle. `check-posts.sh` catches both, but only for non-draft posts.
- **Post renders as one giant paragraph** — missing blank lines between paragraphs in the markdown source.
- **Draft pushed but nothing on the site** — correct. Drafts do not appear until `draft = false` is pushed.
