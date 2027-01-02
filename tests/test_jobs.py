import json
import pathlib
import sys
import types

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from work import jobs  # noqa: E402


@pytest.mark.parametrize("text, years", [
    ("At least five years developing applications", 5), ("5+ years of Python", 5), ("2-5 years of work", 2), ("three (3) years", 3),
    ("3 to 5 years' experience", 3), ("four or more years in ML", 4), ("2 years of SQL and seven years of Java", 7),
    ("A company with 12 years of history", 0), ("Founded 9 years ago", 0), ("In the last 3 years we grew", 0), ("No number here", 0)])
def test_years_in_numbers_and_words(text, years):
    assert jobs.years_asked(text) == years


@pytest.mark.parametrize("text, answer", [
    ("We are unable to sponsor visas", "no"), ("You must have the right to work in the UK", "no"),
    ("We offer visa sponsorship and a relocation package", "help stated"), ("A nice team", "ask"),
    ("Equity and visa sponsorship details were not provided.", "ask"), ("Visa support is not stated. Relocation support is available.", "help stated")])
def test_visa_words(text, answer):
    assert jobs.visa(text) == answer


def test_three_systems_give_one_shape():
    ashby = {"jobs": [{"title": "AI Engineer ", "location": "Zurich", "publishedAt": "2027-01-01T10:00:00Z", "jobUrl": "https://a", "descriptionPlain": "3+ years"},
                      {"title": "Hidden", "isListed": False}]}
    green = {"jobs": [{"title": "AI Engineer", "location": {"name": "Madrid"}, "first_published": "2026-12-04T12:00:00-05:00",
                       "updated_at": "2027-01-02", "absolute_url": "https://g", "content": "&lt;p&gt;five years&lt;/p&gt;"}]}
    lever = [{"text": "AI Engineer", "categories": {"location": "Toronto"}, "createdAt": 1798761600000, "hostedUrl": "https://l", "lists": [{"text": "Need", "content": "<li>2 years</li>"}]}]
    got = [*jobs.rows("ashby", "x", ashby), *jobs.rows("greenhouse", "y", green), *jobs.rows("lever", "z", lever)]
    assert [(j["posted"], j["years"], j["location"]) for j in got] == [("2027-01-01", 3, "Zurich"), ("2026-12-04", 5, "Madrid"), ("2027-01-01", 2, "Toronto")]


def test_cut_off_board_is_read_again():
    full, calls = json.dumps({"jobs": []}), []
    def fetch(url, limit, timeout):
        calls.append(timeout)
        return types.SimpleNamespace(status=200, text=full[:5] if len(calls) == 1 else full)
    assert jobs.read("greenhouse", "big", fetch) == [] and calls == [20, 50]
    with pytest.raises(OSError, match="cut off"):
        jobs.read("greenhouse", "big", lambda *a, **k: types.SimpleNamespace(status=200, text="{"))


def test_old_senior_and_skipped_jobs_go_out_and_failures_are_told():
    def job(title, posted="2027-01-02", years=0):
        return {"title": title, "posted": posted, "years": years, "url": title + posted, "text": "ad"}
    def reader(kind, board):
        if board == "broken":
            raise OSError("status 429")
        return [job("AI Engineer"), job("AI Engineer", "2026-10-01"), job("AI Engineer II", years=6), job("Forward Deployed AI Engineer"), job("Cook")]
    good, failed = jobs.fresh([("ashby", "a"), ("lever", "broken")], "2027-01-01", "ai", "forward", 4, reader)
    assert [j["title"] for j in good] == ["AI Engineer"] and failed == ["lever broken: status 429"]


def test_greenhouse_text_is_read_only_for_a_job_that_fits():
    seen = []
    def reader(kind, board):
        row = {"title": "AI Engineer", "posted": "2027-01-02", "years": 0, "text": "", "kind": "greenhouse", "company": board, "visa": "ask"}
        return [{**row, "id": 1, "url": "1"}, {**row, "id": 2, "url": "2"}, {**row, "id": 3, "url": "3", "title": "Cook"}]
    def fetch(url, **_):
        seen.append(url[-6:])
        return types.SimpleNamespace(status=200, text=json.dumps({"content": "two years" if url.endswith("1") else "At least seven years"}))
    good, failed = jobs.fresh([("greenhouse", "a")], "2027-01-01", "ai", "", 4, reader, lambda j: jobs.full(j, fetch))
    assert seen == ["jobs/1", "jobs/2"] and [(j["id"], j["years"]) for j in good] == [(1, 2)] and not failed


@pytest.mark.parametrize("title, kept", [
    ("Member of Technical Staff, AI Tools", True), ("Member of Technical Staff", True), ("AI Engineer", True),
    ("Staff AI Engineer", False), ("Forward-Deployed AI Engineer", False), ("AI Sales Manager", False), ("Cook", False)])
def test_default_titles(title, kept):
    row = {"title": title, "posted": "2027-01-02", "years": 0, "url": "u", "text": "ad"}
    good, _ = jobs.fresh([("ashby", "a")], "2027-01-01", jobs.TITLE, jobs.SKIP, 4, lambda *_: [row])
    assert bool(good) == kept


def test_part():
    assert jobs.part("2/4") == (2, 4)
    for bad in ("0/4", "5/4", "x"):
        with pytest.raises(Exception, match="write it like"):
            jobs.part(bad)


def test_boards_file():
    assert jobs.boards("ashby openai\n# note\n\nlever mistral # big\nashby openai") == [("ashby", "openai"), ("lever", "mistral")]
    with pytest.raises(SystemExit):
        jobs.boards("linkedin someone")
    with pytest.raises(SystemExit):
        jobs.boards("ashby ../../x")
