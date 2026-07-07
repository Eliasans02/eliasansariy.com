"""Turn a LinkedIn data export into blog posts.

Usage:
    python3 ingest/linkedin.py path/to/Shares.csv

LinkedIn's "Get a copy of your data" archive contains Shares.csv with all
your posts. This script writes each one as a Markdown file into
src/content/blog/, skipping posts that were already imported.
"""

import csv
import re
import sys
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "blog"


def detect_lang(text):
    cyrillic = len(re.findall(r"[а-яА-ЯёЁ]", text))
    latin = len(re.findall(r"[a-zA-Z]", text))
    return "ru" if cyrillic > latin else "en"


def slugify(text, max_words=6):
    words = re.findall(r"[a-zA-Z0-9а-яА-ЯёЁ]+", text.lower())[:max_words]
    translit = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
        "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
        "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
        "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sch",
        "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    }
    slug_words = []
    for word in words:
        slug_words.append("".join(translit.get(ch, ch) for ch in word))
    return "-".join(w for w in slug_words if w) or "post"


def title_from(text):
    first_line = text.strip().splitlines()[0].strip()
    # strip leading emoji/symbols so titles read cleanly
    first_line = re.sub(r"^[^\w«\"']+", "", first_line)
    if len(first_line) > 80:
        first_line = first_line[:77].rsplit(" ", 1)[0] + "..."
    return first_line or "LinkedIn post"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    shares = Path(sys.argv[1])
    if not shares.exists():
        sys.exit(f"not found: {shares}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    written, skipped = 0, 0

    with open(shares, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            text = (row.get("ShareCommentary") or "").strip()
            if not text:
                continue
            date = (row.get("Date") or "").split(" ")[0]  # "2026-06-15 10:30:00"
            link = row.get("ShareLink") or ""

            out = OUT_DIR / f"{date}-{slugify(text)}.md"
            if out.exists():
                skipped += 1
                continue

            title = title_from(text).replace('"', "'")
            body = "\n".join([
                "---",
                f'title: "{title}"',
                f"date: {date}",
                f"lang: {detect_lang(text)}",
                "source: linkedin",
                f"sourceUrl: {link}",
                "---",
                "",
                text,
                "",
            ])
            out.write_text(body, encoding="utf-8")
            written += 1

    print(f"wrote {written} posts, skipped {skipped} already imported -> {OUT_DIR}")


if __name__ == "__main__":
    main()
