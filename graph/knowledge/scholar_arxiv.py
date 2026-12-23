"""Small atomic arXiv OAI-PMH overlay on the pinned cross-disciplinary archive."""

import fcntl
import json
import tempfile
import time
from contextlib import closing
from datetime import UTC, date, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from knowledge import scholar_cache as cache

BASE_DATE = "2026-12-11"
URL = "https://oaipmh.arxiv.org/oai?"


def request(params):
    for attempt in range(4):
        try:
            req = Request(URL + urlencode(params), headers={"User-Agent": "ResearchOntology/1"})
            with urlopen(req, timeout=90) as response:
                return ET.parse(response).getroot()
        except HTTPError as e:
            if e.code != 503 or attempt == 3:
                raise
            time.sleep(max(5, int(e.headers.get("Retry-After", "30"))))


def harvest(start, end, fetch=request, pause=time.sleep):
    params = dict(verb="ListRecords", metadataPrefix="arXivRaw", **{"from": start, "until": end})
    tokens = set()
    while True:
        root = fetch(params)
        problem = root.find("{*}error")
        if problem is not None:
            if not tokens and problem.get("code") == "noRecordsMatch":
                return
            raise ValueError("arXiv response: " + str(problem.text))
        listing = root.find("{*}ListRecords")
        if listing is None or not listing.findall("{*}record"):
            raise ValueError("No arXiv records on page")
        for record in listing.findall("{*}record"):
            head = record.find("{*}header")
            paper = record.find("{*}metadata/{*}arXivRaw")
            if head is None or head.get("status") == "deleted" or paper is None:
                raise ValueError(
                    "Missing or deleted arXiv record. Inspect before advancing the snapshot."
                )
            row = {
                field: paper.findtext("{*}" + field)
                for field in ("id", "title", "authors", "doi", "categories", "abstract", "comments")
            }
            row["versions"] = [
                {"version": v.attrib["version"]} for v in paper.findall("{*}version")
            ]
            row["update_date"] = head.findtext("{*}datestamp")
            if (
                not row["id"]
                or not row["title"]
                or not row["versions"]
                or head.findtext("{*}identifier") != "oai:arXiv.org:" + row["id"]
                or not start <= row["update_date"] <= end
            ):
                raise ValueError("Incomplete or inconsistent arXiv response")
            yield row
        token = listing.findtext("{*}resumptionToken")
        if not token:
            return
        if token in tokens:
            raise ValueError("Repeated arXiv page")
        tokens.add(token)
        params = {"verb": "ListRecords", "resumptionToken": token}
        pause(4)


def overlay():
    path = cache.BASE / "recent.json"
    if not path.exists():
        return {"through": BASE_DATE, "rows": 0}
    meta = json.loads(path.read_text())
    if meta["rows"] and not cache.valid(cache.BASE, meta):
        raise ValueError("Corrupt arXiv update")
    return meta


def update(until=None):
    today = datetime.now(UTC).date().isoformat()
    end = until or today
    cache.inspect("arxiv")
    root = cache.BASE
    with (root / "arxiv.lock").open("a") as lock, closing(cache.connect()) as db:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        before = overlay()
        start = before["through"]
        if date.fromisoformat(end).isoformat() != end or not start <= end <= today:
            raise ValueError(f"Expected date between {start} and {today}")
        cache.reserve()
        with tempfile.TemporaryDirectory(dir=root) as work:
            src = Path(work) / "updates.jsonl"
            batch = Path(work) / "batch.parquet"
            count = 0
            with src.open("w") as f:
                for row in harvest(start, end):
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")
                    count += 1
                    if count % 1300 == 0:
                        print(count, row["update_date"], flush=True)
            meta = dict(before)
            if count:
                if cache.compact(db, "arxiv", src, batch)["rows"] != count:
                    raise ValueError("Incomplete arXiv batch")
                files = [str(batch)]
                if before["rows"]:
                    files.append(str(root / before["file"]))
                new = Path(work) / "overlay.parquet"
                n = db.execute(
                    """COPY (SELECT * FROM read_parquet(?)
                    QUALIFY row_number() OVER (PARTITION BY arxiv ORDER BY update_date DESC,
                    CAST(substr(version,2) AS INT) DESC, filename=?)=1)
                    TO ? (FORMAT PARQUET, COMPRESSION ZSTD)""",
                    [files, files[-1], str(new)],
                ).fetchone()[0]
                sha = cache.digest(new)
                file = f"recent-{sha}.parquet"
                meta = {"file": file, "rows": n, "sha256": sha, "bytes": new.stat().st_size}
                new.replace(root / file)
            meta["through"] = end
            cache.atomic_json(root / "recent.json", meta)
            # Leave the previous generation for existing readers. Reclaim only our
            # content-addressed older files, with a day of grace for long scans.
            keep = {before.get("file"), meta.get("file")}
            for old in root.glob("recent-*.parquet"):
                if (
                    old.name not in keep
                    and not old.is_symlink()
                    and old.stat().st_mtime < time.time() - 86400
                    and old.name == f"recent-{cache.digest(old)}.parquet"
                ):
                    old.unlink()
            print(start, end, count, "harvested,", meta["rows"], "overlay records")


def attach(db):
    files = cache.inspect("arxiv")
    recent = overlay()
    if recent["rows"]:
        db.read_parquet(files).create_view("archive_base")
        db.read_parquet(str(cache.BASE / recent["file"])).create_view("recent")
        db.execute("""CREATE VIEW arxiv AS
            SELECT * FROM archive_base ANTI JOIN recent USING(arxiv)
            UNION ALL SELECT * FROM recent""")
    else:
        db.read_parquet(files).create_view("arxiv")


def version(code, default=None):
    """Keep a newer focused update even if the bulk archive hasn't caught up."""
    if not (cache.BASE / "arxiv" / "manifest.json").is_file():
        return default
    with closing(cache.connect()) as db:
        attach(db)
        rows = db.execute("SELECT version FROM arxiv WHERE arxiv=?", [code]).fetchall()
    if not rows:
        return default
    v = rows[0][0] or ""
    if len(rows) != 1 or not v.startswith("v") or not v[1:].isdigit() or int(v[1:]) < 1:
        raise ValueError("No unique version for " + code)
    return max(default or 0, int(v[1:]))
