"""Refreshes data/calendar.json (GitHub) and data/articles.json (Medium). Keeps the old data if a source is down."""
import datetime, email.utils, json, os, pathlib, urllib.request
import xml.etree.ElementTree as ET
from content import USER, MEDIUM

DATA = pathlib.Path(__file__).parent / "data"


def get(url, body=None, **headers):
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def calendar():
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"
    r = json.loads(get("https://api.github.com/graphql", {"query": q, "variables": {"u": USER}}, Authorization="bearer " + os.environ["GITHUB_TOKEN"]))
    weeks = r["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [[d["date"], d["contributionCount"]] for w in weeks for d in w["contributionDays"]]
    while datetime.date.fromisoformat(days[0][0]).weekday() != 6:  # start on a Sunday
        days.pop(0)
    (DATA / "calendar.json").write_text("[\n" + ",\n".join(map(json.dumps, days)) + "\n]\n")


def articles():
    items = ET.fromstring(get(f"https://medium.com/feed/@{MEDIUM}")).iter("item")
    arts = [{"title": i.findtext("title").strip(), "url": i.findtext("link").split("?")[0],
             "date": email.utils.parsedate_to_datetime(i.findtext("pubDate")).date().isoformat()} for i in items]
    if arts:
        (DATA / "articles.json").write_text(json.dumps(arts, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


for job in (calendar, articles):
    try:
        job()
    except Exception as e:
        print(f"::warning::{job.__name__}: {e!r}, keeping previous data")
