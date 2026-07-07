# eliasansariy.com

Permanent home for everything I write. Platforms come and go; this repo stays.

Built with [Astro](https://astro.build), deployed on Cloudflare Pages.

## How it works

- Every post is a Markdown file in `src/content/blog/`, named `YYYY-MM-DD-slug.md`.
- Frontmatter: `title`, `date`, `lang` (`ru`/`en`), and optional `source` /
  `sourceUrl` pointing at where it was first published.
- The Markdown files in git are the archive. The site is just a view of them.

## Writing a new post

Create `src/content/blog/2026-07-07-my-post.md`:

```markdown
---
title: "My post"
date: 2026-07-07
lang: en
---

Text goes here.
```

## Importing LinkedIn posts

1. LinkedIn → Settings & Privacy → Data privacy → **Get a copy of your data**
   → select "Download larger data archive". The archive arrives by email
   within ~24 hours.
2. Unzip it and run:

```sh
python3 ingest/linkedin.py path/to/Shares.csv
```

Each post becomes a Markdown file. Already-imported posts are skipped, so
re-running on a fresh export only picks up what's new.

## Commands

| Command           | Action                              |
| :---------------- | :---------------------------------- |
| `npm run dev`     | Dev server at `localhost:4321`      |
| `npm run build`   | Build production site to `./dist/`  |
| `npm run preview` | Preview the build locally           |
