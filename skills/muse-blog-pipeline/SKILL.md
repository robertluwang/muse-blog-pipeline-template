# Muse Blog Pipeline

Replace YOUR_USERNAME, YOUR_TECH_REPO, and YOUR_PERSONAL_REPO with your own values during setup. If you run one blog, delete the other blog's lines.

## Pull and scaffold

- Pull the target clone before writing because commits from the user's other devices can land at any time and change site conventions.

- Run `git fetch origin` and `git pull --rebase origin main` in the target clone and read what changed before writing.

- Match the conventions of the latest posts rather than memory when the latest posts and this skill disagree, and mention the drift to the user.

- Work in YOUR_TECH_REPO at `~/pdata/github/YOUR_TECH_REPO` for the tech blog and in YOUR_PERSONAL_REPO at `~/pdata/github/YOUR_PERSONAL_REPO` for the personal blog.

- Scaffold every post with the repo script by running `bash scripts/new-post.sh "<Title>" --slug <slug> --tags a,b,c` because the script may not be executable in the clone.

- Keep the scaffold front matter shape with a TOML block that holds date, draft, title, tags, and the cover params.

- Keep `relative = true` in the cover params because og:image resolves against the site root and social cards fail without it while the page still looks fine.

- Create and commit posts as drafts and flip draft to false only when the user says publish.

## Draft and verify the body

- Write the body with the human-writing skill for both blogs and keep one writing skill for both sites.

- Write in first person with real commands and real numbers and aim for 1000 to 2000 words.

- Apply the human-writing red-line checklist before saving the draft.

- Separate every paragraph in the markdown source with a blank line because Goldmark folds single newlines and a body written with single newlines renders as one giant paragraph.

- Check paragraph separation in the source before validation because `check-posts.sh` does not catch missing blank lines.

- Count the body paragraphs in the source and keep that count for the live page spot check after publishing.

- Verify every factual claim in the draft with a live check before publishing and count a claim as verified only when the exact operation in the claim succeeds.

- Correct the post honestly and push a correction commit when a published claim later collapses.

- Append the user's configured footer block at the end of the body if one is set in CONFIG.yaml. Append nothing if no footer is configured.

## Create and check the banner

- Use the tech-blog-visual skill for YOUR_TECH_REPO and the personal-blog-visual skill for YOUR_PERSONAL_REPO and never swap the two banner skills.

- Read the generated banner and check every string and number in the image against the facts in the post.

- Regenerate the banner or composite exact text locally when any small print in the image is wrong.

- Install the banner with `python3 scripts/fit-banner.py <image> content/posts/<bundle>/banner.png` rather than a plain copy so the pipeline crops it to 1200 by 630 and archives the original under `banners/originals/`.

- Keep the banner filename in sync with the front matter and use `banner.jpg` when the source image is JPEG.

## Validate and push the draft

- Run `bash scripts/check-posts.sh` and require it to pass.

- Flip draft to false and run `bash scripts/check-posts.sh` again before publishing because drafts are listed and skipped and a passing run on a draft proves little.

- Confirm the fully checked run covers the cover file, the `relative = true` setting, a cover under about 500 KB near a 1.91 to 1 ratio, and a date that is not in the future.

- Push only through the GitHub API with `python3 ~/workspace/custom-connectors/custom.github/bin/gh_api_push.py --owner YOUR_USERNAME --repo <YOUR_TECH_REPO|YOUR_PERSONAL_REPO> --message "..." --local-root <clone> --file content/posts/<bundle>/index.md --file content/posts/<bundle>/banner.png` and never use `git push` from the Muse VM.

- Sync the clone after a push with `git fetch origin` and `git reset --hard origin/main`.

- Remember that `gh` is deliberately logged out on this VM and the only GitHub credential is the fine-grained vault PAT scoped to the blog repos.

- Never run `gh auth login` and never propose an account-wide token.

- Treat public reads such as `git ls-remote`, fetch, and pull as proof of nothing about write access because public repos read fine with no credential.

- Pull before every push and redo the step on top of current main when the API push reports a moved base or the clone is behind.

## Publish and verify the live page

- Poll the post URL after publishing until it returns 200 because deployment takes a minute or two.

- Check the live page title and extract the og:image URL and confirm that URL also returns 200.

- Confirm the post appears on the homepage.

- Count the paragraphs on the live page and compare that count with the source body paragraph count, allowing only for the footer block.

- Fix the source paragraph separation and push a correction commit when the live count collapses toward one paragraph.

- Report the bundle path, the draft or published state, the check-posts result, and whether the post was actually checked or skipped as a draft.

- Report the commit hash for every push and report the live URL with the page status, the og:image status, the homepage check, and the live paragraph count when published.

- Report a push or a deployment as done only on the strength of the remote ref or the live page, never on a command merely starting.

## Available connectors

- The custom GitHub connector installed from `connector/custom-github/` in the template repo, for the vault PAT route that the GitHub API push tool uses.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

## Alternatives for better results

- Follow the latest published posts when site conventions drift and surface the drift instead of hand-editing conventions silently.

- Keep a post as a pushed draft when any fact, banner detail, or validation check is still open because a draft does not appear on the site.
