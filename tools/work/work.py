"""Small exact jobs for the work modules, so that no model does them by opinion.

score         W2: clean workspace/w2/leads.csv, add points and sort it
ready         W5: read GitHub facts and label a product ready, pilot_only or not_ready
audit-add     W3: add one line to the decision audit chain
audit-check   W3: check that no record and no audit line was changed
"""
import argparse
import csv
import datetime
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARTS = ("fit", "need", "timing", "reach")
FIRST = "0" * 64


def config(folder):
    return yaml.safe_load((ROOT / "modules" / "work" / folder / "config.yaml").read_text(encoding="utf-8"))


def today():
    return datetime.date.today()


# W2 leads

HOST = re.compile(r"(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]*[a-z0-9]")
SITE_COLUMNS = ("domain", "website", "email")


def domain(text):
    """One name for a website or mail address, however it is written. A text that cannot be read stops the work."""
    try:
        link = text.strip()
        if re.search(r"[\s,;\\]", link) or link.count("@") > 1:  # two addresses in one cell would hide the first
            raise ValueError
        host = urllib.parse.urlsplit(link if "://" in link else "//" + link).hostname or ""
        host = host.rstrip(".").encode("idna").decode("ascii").lower().removeprefix("www.")
    except ValueError:
        host = ""
    if not HOST.fullmatch(host):
        raise ValueError(f"{text!r} is not a website or mail address")
    return host


def blocked_sites(path):
    """Read do-not-contact.csv. With a header, use its domain, website and email columns. Without one, use the first column."""
    if not path.exists():
        return set()
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    head = [c.strip().lower() for c in rows[0]] if rows else []
    use = [i for i, c in enumerate(head) if c in SITE_COLUMNS]
    found = set()
    for n, row in enumerate(rows[1:] if use else rows, 2 if use else 1):
        if not any(c.strip() for c in row):
            continue
        cells = [row[i] for i in (use or [0]) if i < len(row) and row[i].strip()]
        try:
            found |= {domain(c) for c in cells or [""]}
        except ValueError as e:
            raise ValueError(f"do-not-contact.csv, line {n}: {e}. Nothing was scored.") from None
    return found


def safe_cell(value):
    """A web text that starts like a formula must not run when the CSV opens in Excel."""
    text = str(value)
    return "'" + text if text[:1] in ("=", "+", "-", "@", "\t", "\r") else text


def score(leads, blocked, cfg, day):
    """Rate each part 0 to 10. Points = weight * rate / 10. Blocked names go out, one row per domain."""
    weights, stop = {p: cfg["scoring"][p] for p in PARTS}, {domain(b) for b in blocked if b.strip()}
    if sum(weights.values()) != 100:
        raise ValueError("The weights in the W2 config must add up to 100")
    best, removed = {}, []
    for lead in leads:
        site = domain(lead["domain"])
        if any(site == s or site.endswith("." + s) for s in stop):
            removed.append((lead["name"], "do not contact"))
            continue
        for p in PARTS:
            rate = float(lead[p])
            if not 0 <= rate <= 10:
                raise ValueError(f"{lead['name']}: {p} must be 0 to 10")
            if rate and not lead.get(f"{p}_source", "").startswith("http"):
                raise ValueError(f"{lead['name']}: {p} has points but no source link")
        points = {f"{p}_points": round(weights[p] * float(lead[p]) / 10, 1) for p in PARTS}
        total = round(sum(points.values()), 1)
        age = (day - datetime.date.fromisoformat(lead["checked_on"])).days
        row = {**lead, "domain": site, **points, "total": total, "call_first": "yes" if total >= cfg["scoring"]["call_first_above"] else "no",
               "stale": "yes" if age > cfg["hygiene"]["recheck_after_days"] else "no"}
        if site in best:
            removed.append((lead["name"], f"same website as {best[site]['name']}"))
        if site not in best or total > best[site]["total"]:
            best[site] = row
    return sorted(best.values(), key=lambda r: -r["total"]), removed


def score_file(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        leads, fields = list(reader), list(reader.fieldnames or [])
    rows, removed = score(leads, blocked_sites(path.with_name("do-not-contact.csv")), config("02-lead-researcher"), today())
    shutil.copy2(path, path.with_name(f"{path.stem}-before-{datetime.datetime.now():%Y%m%d-%H%M%S}.csv"))
    with open(path, "w", encoding="utf-8-sig", newline="") as f:  # also with no rows left, so that a blocked lead never stays
        w = csv.DictWriter(f, list(rows[0]) if rows else fields)
        w.writeheader()
        w.writerows({k: safe_cell(v) for k, v in r.items()} for r in rows)
    return rows, removed


# W5 readiness

def label(facts, rules):
    """ready needs every rule. pilot_only needs passing tests and few critical issues."""
    want = rules["ready_when"]
    failing = [k for k in ("tests_pass", "release_exists", "user_guide_exists") if want.get(k) and not facts[k]]
    if facts["open_critical_issues"] > want["open_critical_issues"]:
        failing.append("open_critical_issues")
    if not failing:
        return "ready", failing
    pilot = facts["tests_pass"] and facts["open_critical_issues"] <= rules["pilot_when"]["open_critical_issues_max"]
    return ("pilot_only" if pilot else "not_ready"), failing


def gh(*args):
    done = subprocess.run(["gh", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=60)
    if done.returncode:
        raise RuntimeError(f"gh {args[0]} {args[1]} did not work: {done.stderr.strip()[:200]}")
    return json.loads(done.stdout or "[]")


def collect(product, known):
    """Read only. Only the named workflow on the newest commit of the branch counts as a test.
    `known` holds critical problems you know about that are not GitHub issues yet."""
    if not product.get("workflow"):
        raise ValueError(f"{product['name']}: name its test workflow in the W5 config, for example workflow: checks.yml")
    repo = [] if product["repository"] == "." else ["--repo", product["repository"]]
    place = "{owner}/{repo}" if product["repository"] == "." else product["repository"]
    commit = gh("api", f"repos/{place}/commits/{urllib.parse.quote(product.get('branch') or 'HEAD', safe='')}")["sha"]
    runs = gh("run", "list", *repo, "--workflow", product["workflow"], "--commit", commit, "--status", "completed", "--limit", "1", "--json", "conclusion,headSha,url")
    runs = [r for r in runs if r["headSha"] == commit]
    releases = gh("release", "list", *repo, "--limit", "1", "--json", "tagName,publishedAt")
    issues = gh("issue", "list", *repo, "--state", "open", "--label", "critical", "--limit", "100", "--json", "number,title")
    critical = [f"#{i['number']} {i['title']}" for i in issues] + list(known)
    return {"tests_pass": bool(runs) and runs[0]["conclusion"] == "success", "test_run": runs[0]["url"] if runs else None, "commit": commit,
            "version": releases[0]["tagName"] if releases else commit[:7],
            "release_exists": bool(releases), "user_guide_exists": (ROOT / product["guide"]).is_file() if product.get("guide") else False,
            "open_critical_issues": len(critical), "critical": critical}


# W3 audit chain
# The chain finds changes made by mistake. Somebody who can write the file can also build a new chain.
# Only a code from audit_head, kept by the user in another place, can show that.

def sha(data):
    return hashlib.sha256(data).hexdigest()


def content(path):
    return sha(path.read_bytes().replace(b"\r\n", b"\n"))


def audit_lines(log):
    return log.read_text(encoding="utf-8").splitlines() if log.exists() else []


def audit_head(log):
    """Line count and hash of the last line. The user keeps it outside this folder."""
    lines = audit_lines(log)
    return f"{len(lines)}:{sha(lines[-1].encode()) if lines else FIRST}"


def audit_add(log, record, action):
    bad = audit_check(log, skip=record.name)
    if bad:
        raise ValueError("The chain is already broken, so nothing was added: " + "; ".join(bad))
    lines = audit_lines(log)
    row = {"time": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "record": record.name, "action": action,
           "sha256": content(record), "previous": sha(lines[-1].encode()) if lines else FIRST}
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row) + "\n")
    return row


def audit_check(log, skip=None, expect=None):
    """Problems found. The last hash of each record must match its file. `skip` is a record that is about to be logged again.
    `expect` is an earlier code from audit_head. That line must still be there, unchanged."""
    bad, previous, last = [], FIRST, {}
    if expect is not None:
        if not re.fullmatch(r"[1-9]\d*:[0-9a-f]{64}", expect):
            raise ValueError("The kept code must look like 12:64 letters and numbers")
        count, value = expect.split(":")
        lines = audit_lines(log)
        if len(lines) < int(count) or sha(lines[int(count) - 1].encode()) != value:
            bad.append(f"kept code: line {count} is missing or was changed, so the trail was cut or written again")
    for n, line in enumerate(audit_lines(log), 1):
        try:
            row = json.loads(line)
            if row["previous"] != previous:
                bad.append(f"line {n}: does not follow line {n - 1}")
            last[row["record"]] = row["sha256"]
        except (ValueError, KeyError, TypeError):
            bad.append(f"line {n}: cannot be read")
        previous = sha(line.encode())
    folder = log.parent / "records"
    for name, value in last.items():
        path = folder / pathlib.PurePath(name).name
        if not path.exists():
            bad.append(f"{name}: the file is missing")
        elif name != skip and content(path) != value:
            bad.append(f"{name}: the text was changed after it was logged")
    bad += [f"{p.name}: not in the audit trail" for p in sorted(folder.glob("*.md")) if p.name not in last and p.name != skip]
    return bad


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("score").add_argument("file", nargs="?", type=pathlib.Path, default=ROOT / "workspace/w2/leads.csv")
    r = sub.add_parser("ready")
    r.add_argument("product")
    r.add_argument("--known", action="append", default=[], help="a critical problem that is not a GitHub issue yet")
    a = sub.add_parser("audit-add")
    a.add_argument("record", type=pathlib.Path)
    a.add_argument("--action", choices=["accepted", "replaced", "reviewed"], default="accepted")
    sub.add_parser("audit-check").add_argument("--expect", help="the code you kept from an earlier audit-add")
    o = p.parse_args(argv)
    log = ROOT / "workspace/w3/audit.jsonl"
    if o.command == "score":
        rows, removed = score_file(o.file)
        for row in rows:
            print(f"{row['total']:>5}  {row['name']}  " + "  ".join(f"{x} {row[x + '_points']}" for x in PARTS))
        for name, why in removed:
            print(f"removed: {name} ({why})")
    elif o.command == "ready":
        cfg = config("05-product-to-deployment")
        product = next((x for x in cfg["products"] if x["name"].lower() == o.product.lower()), None)
        if not product:
            sys.exit(f"{o.product} is not in the products list of the W5 config")
        facts = collect(product, o.known)
        name, failing = label(facts, cfg["readiness"])
        out = ROOT / "workspace/w5" / product["name"].lower().replace(" ", "-") / "status.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"product": product["name"], "checked_on": str(today()), "label": name, "failing_rules": failing, **facts}, indent=2), encoding="utf-8")
        print(f"{product['name']}: {name}. Failing rules: {', '.join(failing) or 'none'}. Saved {out.relative_to(ROOT).as_posix()}")
    elif o.command == "audit-add":
        record = o.record.resolve()
        if record.parent != (log.parent / "records").resolve():
            sys.exit("Records must be in workspace/w3/records")
        audit_add(log, record, o.action)
        print(f"Logged {record.name}. Keep this code outside this folder: {audit_head(log)}")
    else:
        bad = audit_check(log, expect=o.expect)
        note = "It matches the code you kept." if o.expect else "Without a kept code, this cannot show that the whole file was written again."
        print("\n".join(bad) if bad else f"No change found in {len(audit_lines(log))} lines. {note}")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
