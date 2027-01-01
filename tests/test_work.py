import datetime
import json
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from work import work  # noqa: E402

DAY = datetime.date(2027, 1, 2)
CFG = {"scoring": {"fit": 35, "need": 30, "timing": 20, "reach": 15, "call_first_above": 70}, "hygiene": {"recheck_after_days": 90}}
RULES = {"ready_when": {"tests_pass": True, "open_critical_issues": 0, "release_exists": True, "user_guide_exists": True},
         "pilot_when": {"open_critical_issues_max": 1}}


def lead(name, site, rate=8, **more):
    row = {"name": name, "domain": site, "checked_on": "2027-01-02"}
    for p in work.PARTS:
        row |= {p: str(rate), f"{p}_source": "https://example.com/a"}
    return row | more


def test_points_add_up_and_best_comes_first():
    rows, removed = work.score([lead("Low", "low.com", 5), lead("High", "https://www.high.com/about", 9)], [], CFG, DAY)
    assert [(r["name"], r["total"], r["call_first"]) for r in rows] == [("High", 90.0, "yes"), ("Low", 50.0, "no")]
    assert all(r["total"] == pytest.approx(sum(r[f"{p}_points"] for p in work.PARTS)) for r in rows) and not removed


def test_blocked_and_double_leads_go_out():
    rows, removed = work.score([lead("A", "a.com", 5), lead("A again", "www.a.com", 7), lead("B", "shop.b.com")], ["info@b.com", ""], CFG, DAY)
    assert [r["name"] for r in rows] == ["A again"] and len(removed) == 2


def test_old_facts_are_marked_and_points_need_a_source():
    assert work.score([lead("A", "a.com", checked_on="2026-09-01")], [], CFG, DAY)[0][0]["stale"] == "yes"
    with pytest.raises(ValueError, match="no source"):
        work.score([lead("A", "a.com", need_source="")], [], CFG, DAY)
    with pytest.raises(ValueError, match="0 to 10"):
        work.score([lead("A", "a.com", 11)], [], CFG, DAY)


def test_score_file_keeps_a_copy_and_stops_formulas(tmp_path, monkeypatch):
    f = tmp_path / "leads.csv"
    row = lead("=HYPERLINK(1)", "a.com")
    f.write_text(",".join(row) + "\n" + ",".join(row.values()) + "\n", encoding="utf-8")
    monkeypatch.setattr(work, "config", lambda _: CFG)
    work.score_file(f)
    assert "'=HYPERLINK" in f.read_text(encoding="utf-8-sig") and len(list(tmp_path.glob("leads-before-*.csv"))) == 1


@pytest.mark.parametrize("change,expected", [
    ({}, "ready"), ({"release_exists": False}, "pilot_only"), ({"open_critical_issues": 1}, "pilot_only"),
    ({"open_critical_issues": 2}, "not_ready"), ({"tests_pass": False}, "not_ready")])
def test_readiness_comes_from_the_rules(change, expected):
    facts = {"tests_pass": True, "open_critical_issues": 0, "release_exists": True, "user_guide_exists": True} | change
    assert work.label(facts, RULES)[0] == expected


def test_audit_chain_finds_changes(tmp_path):
    log, records = tmp_path / "audit.jsonl", tmp_path / "records"
    records.mkdir()
    one, two = records / "0001-a.md", records / "0002-b.md"
    one.write_text("we use LanceDB", encoding="utf-8")
    work.audit_add(log, one, "accepted")
    two.write_text("we use Python", encoding="utf-8")
    assert work.audit_check(log) == ["0002-b.md: not in the audit trail"]
    work.audit_add(log, two, "accepted")
    assert work.audit_check(log) == []
    one.write_text("we use something else", encoding="utf-8")
    assert "changed after" in work.audit_check(log)[0]
    with pytest.raises(ValueError, match="already broken"):
        work.audit_add(log, two, "reviewed")
    work.audit_add(log, one, "reviewed")
    lines = log.read_text(encoding="utf-8").splitlines()
    log.write_text("\n".join([json.dumps(json.loads(lines[0]) | {"time": "2020"})] + lines[1:]) + "\n", encoding="utf-8")
    assert any("line 2" in x for x in work.audit_check(log))
    log.write_text("not json\n", encoding="utf-8")
    assert any("cannot be read" in x for x in work.audit_check(log))
