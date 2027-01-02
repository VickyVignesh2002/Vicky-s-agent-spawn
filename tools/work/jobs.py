"""P7: collect fresh jobs from employers' own hiring systems. No login, no LinkedIn, no personal data is sent.

fresh --since 2027-01-01   read each board in workspace/p7/boards.txt, write workspace/p7/fresh.json
fresh --since 2027-01-01 --part 1/4   read only the first quarter, write fresh-1.json. Run the parts at the same time

boards.txt has one board on each line, for example: ashby openai, greenhouse gitlab, lever mistral
"""
import argparse
import concurrent.futures
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from gate import safe_fetch  # noqa: E402

URLS = {"ashby": "https://api.ashbyhq.com/posting-api/job-board/{}?includeCompensation=true",
        "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
        "lever": "https://api.lever.co/v0/postings/{}?mode=json"}
TITLE = r"\bai\b|agent|llm|gen ?ai|generative|machine learning|\bml\b|member of technical staff"
# "Member of Technical Staff" is a normal engineer at many startups. "Staff Engineer" is a senior level.
SKIP = r"forward[- ]deployed|\b(intern|internship|director|manager|principal|sales)\b|(?<!technical )\bstaff\b"
WORDS = {w: str(n) for n, w in enumerate("one two three four five six seven eight nine ten eleven twelve".split(), 1)}
NUMBER = re.compile(r"\b(" + "|".join(WORDS) + r")\b(?=[\s+-]*(?:\(\d+\)\s*)?(?:or more\s+|plus\s+|to\s+\w+\s+)?(?:years?|yrs?)\b)", re.I)
YEARS = re.compile(r"(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*\d{1,2}\s*\+?)?\s*(?:\(\d+\)\s*)?(?:or more\s*)?(?:years?|yrs?)\b(?=(.{0,40}))", re.I)
HISTORY = re.compile(r"\s*(ago|old|in a row|of history|runway|in business|anniversary)", re.I)
BEFORE = re.compile(r"(past|last|next|within|founded|our team has|we have|combined)\s*$", re.I)
NO_VISA = re.compile(r"(not|unable to|cannot|can.t|don.t|won.t)\b.{0,40}\bsponsor|no (visa )?sponsor|without .{0,30}sponsorship"
                     r"|must (already )?(have|hold|be).{0,40}(right to work|work permit|authori[sz]ed to work|eligible to work)", re.I)
SILENT = re.compile(r"(visa|sponsorship|relocation)[^.]{0,40}\b(not|n.t)\b.{0,12}(provided|stated|specified|mentioned|disclosed)", re.I)
VISA = re.compile(r"visa (sponsor|support|assist)|sponsor.{0,20}visa|relocation (support|package|assistance|help)", re.I)


def plain(text):
    text = html.unescape(html.unescape(text or ""))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text)).strip()


def years_asked(text):
    """Highest number of years the ad asks for. It also reads numbers in words, such as 'at least five years'."""
    text = NUMBER.sub(lambda m: WORDS[m[1].lower()], text)
    found = [int(m[1]) for m in YEARS.finditer(text)
             if int(m[1]) <= 15 and not HISTORY.match(m[2]) and not BEFORE.search(text[max(0, m.start() - 40):m.start()])]
    return max(found, default=0)


def visa(text):
    return "no" if NO_VISA.search(text) else "help stated" if VISA.search(SILENT.sub(" ", text)) else "ask"


def day(value):
    if isinstance(value, (int, float)):
        return datetime.datetime.fromtimestamp(value / 1000, datetime.timezone.utc).date().isoformat()
    return (value or "")[:10]


def rows(kind, board, data):
    """One shape for the three systems. The date is the employer's own first date."""
    for j in data if kind == "lever" else data.get("jobs", []):
        if kind == "ashby":
            if j.get("isListed") is False:
                continue
            place = "; ".join([j.get("location") or "", *(p.get("location", "") for p in j.get("secondaryLocations") or [])])
            row = (j["title"], place, j.get("publishedAt"), j.get("jobUrl"), j.get("descriptionPlain"),
                   (j.get("compensation") or {}).get("compensationTierSummary"))
        elif kind == "greenhouse":
            row = (j["title"], (j.get("location") or {}).get("name"), j.get("first_published"), j.get("absolute_url"), j.get("content"), "")
        else:
            lists = " ".join(f"{x.get('text', '')} {x.get('content', '')}" for x in j.get("lists") or [])
            row = (j["text"], (j.get("categories") or {}).get("location"), j.get("createdAt"), j.get("hostedUrl"),
                   f"{j.get('descriptionPlain') or ''} {lists} {j.get('additionalPlain') or ''}", "")
        title, place, date, url, text, pay = row
        text = plain(text)
        yield {"kind": kind, "id": j.get("id"), "company": board, "title": title.strip(), "location": (place or "").strip("; "), "posted": day(date), "url": url,
               "pay": pay or "", "years": years_asked(text), "visa": visa(text), "text": text[:14000]}


def read(kind, board, fetch=safe_fetch.fetch):
    """A big board can be cut off when time runs out. Broken JSON means: read it again with more time."""
    for seconds in (20, 50):
        page = fetch(URLS[kind].format(board), limit=60_000_000, timeout=seconds)
        if page.status != 200:
            raise OSError(f"status {page.status}")
        try:
            return list(rows(kind, board, json.loads(page.text)))
        except ValueError:
            continue
    raise OSError("the answer was cut off twice")


def full(job, fetch=safe_fetch.fetch):
    """The Greenhouse list has no ad text, which makes it 20 times smaller. Read the text only for a job that fits."""
    if job["text"] or "greenhouse" not in job.get("kind", ""):
        return job
    page = fetch(f"{URLS['greenhouse'].format(job['company'])}/{job['id']}", limit=3_000_000, timeout=20)
    if page.status != 200:
        raise OSError(f"status {page.status} for the ad text of {job['title']}")
    text = plain(json.loads(page.text).get("content"))
    return {**job, "years": years_asked(text), "visa": visa(text), "text": text[:14000]}


def boards(text):
    out = []
    for line in text.splitlines():
        part = line.split("#")[0].split()
        if part and (len(part) != 2 or part[0] not in URLS or not re.fullmatch(r"[\w.-]+", part[1])):
            raise SystemExit(f"Cannot read this line in boards.txt: {line}")
        if part:
            out.append(tuple(part))
    return list(dict.fromkeys(out))


def fresh(items, since, title, skip, most_years, reader=read, text_reader=full):
    """Jobs on or after the date, with a fitting title and not too many years. Also the boards that failed."""
    def one(item):
        try:
            fits = [j for j in reader(*item) if j["posted"] >= since and re.search(title, j["title"], re.I)
                    and not (skip and re.search(skip, j["title"], re.I))]
            return [j for j in map(text_reader, fits) if j["years"] <= most_years], None
        except Exception as error:
            return [], f"{item[0]} {item[1]}: {str(error)[:80]}"
    good, failed = {}, []
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for jobs, error in pool.map(one, items):
            failed += [error] if error else []
            good.update({j["url"]: j for j in jobs})
    return sorted(good.values(), key=lambda j: j["posted"], reverse=True), failed


def part(value):
    m = re.fullmatch(r"(\d+)/(\d+)", value)
    if not m or not 1 <= int(m[1]) <= int(m[2]):
        raise argparse.ArgumentTypeError("write it like 1/4")
    return int(m[1]), int(m[2])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["fresh"])
    p.add_argument("--since", required=True, type=lambda v: datetime.date.fromisoformat(v).isoformat())
    p.add_argument("--title", default=TITLE)
    p.add_argument("--skip", default=SKIP)
    p.add_argument("--years", type=int, default=4)
    p.add_argument("--part", type=part, default=(1, 1))
    a = p.parse_args()
    home = ROOT / "workspace" / "p7"
    if not (home / "boards.txt").exists():
        raise SystemExit("workspace/p7/boards.txt is missing. Write one board on each line, such as: ashby openai")
    items = boards((home / "boards.txt").read_text(encoding="utf-8"))[a.part[0] - 1::a.part[1]]
    name = "fresh.json" if a.part[1] == 1 else f"fresh-{a.part[0]}.json"
    jobs, failed = fresh(items, a.since, a.title, a.skip, a.years)
    (home / name).write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    for j in jobs:
        print(j["posted"], j["company"], "|", j["title"], "|", j["location"][:50], "| years", j["years"] or "?", "| visa", j["visa"], "|", j["url"])
    print(f"{len(jobs)} jobs from {len(items) - len(failed)} of {len(items)} boards. Saved in workspace/p7/{name}")
    for f in failed[:20]:
        print("not read:", f)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
