# Example blog

A minimal Hugo blog skeleton showing the parts the Muse pipeline depends on. It is a demo, not anyone's real blog.

Two ways to use it:

1. **You already have a Hugo blog.** Copy `scripts/` into your repo and adapt the CI workflow. That is all the pipeline needs from the blog side.
2. **You are starting fresh.** Copy this folder into a new GitHub repo, add a theme, and enable GitHub Pages.

For a fresh start with PaperMod:

```bash
git init
git submodule add --depth=1 https://github.com/adityatelange/hugo-PaperMod.git themes/papermod
cp hugo.toml.example hugo.toml   # then edit baseURL, title, author
mkdir -p .github/workflows
cp workflows/hugo.yml.example .github/workflows/hugo.yml  # then edit baseURL
```

Then in the GitHub repo settings, set Pages source to GitHub Actions, and push to `main`.

The scripts:

- `scripts/new-post.sh "Title" --slug short-slug --tags a,b,c` scaffolds a draft post bundle with correct front matter, including `relative = true` for the cover image.
- `scripts/check-posts.sh` validates front matter: cover file exists, `relative = true` present, cover size and ratio sane, date not in the future. Drafts are listed and skipped, and it also runs in CI.
- `scripts/fit-banner.py <image> <bundle>/banner.png` normalises a banner to 1200x630 and archives the original under `banners/originals/` (gitignored).

`content/posts/hello-pipeline/` is a demo draft post showing the bundle shape. Delete it once your own first post exists.
