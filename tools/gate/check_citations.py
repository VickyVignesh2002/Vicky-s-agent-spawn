"""Check links and quotes in a Markdown draft.

A quote is checked when it is at least 20 characters, in double quotes, on the same line as a link.
"""
import concurrent.futures
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import safe_fetch  # noqa: E402

LINK = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)|(?<![(\w])(https?://[^\s)>|]+)")
QUOTE = re.compile(r"[\"\u201c]([^\"\u201c\u201d]{20,})[\"\u201d]")


def fetch(url):
    try:
        page = safe_fetch.fetch(url)
    except (OSError, ValueError):
        return "cannot open", ""
    if page.status in (404, 410):
        return "dead", ""
    if not 200 <= page.status < 300:
        return "cannot open", ""
    return "ok", None if "pdf" in page.content_type else page.text


def plain(text):
    text = re.sub(r"(?is)<(script|style).*?</\1>", " ", text)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = text.translate(str.maketrans("\u2018\u2019\u201c\u201d\u00a0", "''\"\" "))
    return re.sub(r"\W+", " ", text).lower().strip()


def parse(md):
    found = []
    for n, line in enumerate(re.sub(r"(?s)```.*?```", lambda m: "\n" * m.group().count("\n"), md).splitlines(), 1):
        urls = [(a or b).rstrip(".,;") for a, b in LINK.findall(line)]
        quotes = QUOTE.findall(line)
        found += [(n, u, quotes) for u in urls]
    return found


def check(md, fetcher=fetch):
    items = parse(md)
    urls = list(dict.fromkeys(u for _, u, _ in items))
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        pages = dict(zip(urls, pool.map(fetcher, urls)))
    rows = []
    for line in sorted({n for n, _, _ in items}):
        here = [(u, q) for n, u, q in items if n == line]
        texts = [pages[u][1] for u, _ in here]
        for u, quotes in here:
            state, text = pages[u]
            if state == "ok" and quotes:
                if text is None:
                    state = "check by hand (PDF)"
                elif any(not any(t and plain(q) in plain(t) for t in texts) for q in quotes):
                    state = "quote missing"
            rows.append((line, u, state))
    return rows


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("Usage: check_citations.py <draft.md>", file=sys.stderr)
        return 2
    rows = check(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    for line, url, state in rows:
        print(f"line {line}: {state}: {url}")
    bad = sum(s in ("dead", "quote missing") for _, _, s in rows)
    print(f"{len(rows)} links, {bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
