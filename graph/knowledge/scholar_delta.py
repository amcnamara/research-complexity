"""On-demand, paginated updates for specific public paper identifiers."""

import gzip
import hashlib
import json
import os
import re
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from knowledge.scholar_cache import HOME

URL = "https://api.semanticscholar.org/graph/v1/paper/"
FORMATS = {
    "arxiv": r"(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7})",
    "doi": r"10\.\d{4,9}/[^\s]+",
    "s2": r"[a-f0-9]{40}",
    "cid": r"\d{1,10}",
}
PREFIX = {"arxiv": "ARXIV:", "doi": "DOI:", "s2": "", "cid": "CorpusId:"}


def normalize(uid):
    name, _, value = uid.strip().lower().partition(":")
    if name == "arxiv":
        value = re.sub(r"v[0-9]+$", "", value)
    if name not in FORMATS or not re.fullmatch(FORMATS[name], value):
        raise ValueError("Expected arxiv:, doi:, s2: or cid: and a public paper identifier")
    return name, value


def cache_file(uid, side, provider):
    key = hashlib.sha256((provider + "/" + uid + "/" + side).encode()).hexdigest()
    return HOME / "updates" / (key + ".json.gz")


def fetch_page(url):
    req = Request(url, headers={"User-Agent": "ResearchOntology/1"})
    key = os.getenv("S2_API_KEY")
    if key and url.startswith(URL):
        req.add_unredirected_header("x-api-key", key)
    with urlopen(req, timeout=50) as r:
        return json.load(r)


def collect(uid, side, fetch=fetch_page, pause=time.sleep):
    name, value = normalize(uid)
    path = URL + quote(PREFIX[name] + value, safe=":") + "/" + side
    field = {"citations": "citingPaper", "references": "citedPaper"}[side]
    offset = 0
    rows = []
    while True:
        params = urlencode({"offset": offset, "limit": 500, "fields": "title,externalIds,year"})
        page = fetch(path + "?" + params)
        if page.get("offset") != offset or not isinstance(page.get("data"), list):
            raise ValueError("Unexpected page for " + uid)
        for entry in page["data"]:
            paper = entry[field]
            if not isinstance(paper, dict) or not (paper.get("paperId") or paper.get("title")):
                raise ValueError("Missing endpoint for " + uid)
            rows.append(paper)
        if "next" not in page:
            return rows
        nxt = page["next"]
        if nxt != offset + len(page["data"]) or nxt <= offset:
            raise ValueError("Noncontiguous citation pages for " + uid)
        offset = nxt
        pause(1.2)


def openalex(uid, side, fetch=fetch_page, pause=time.sleep):
    name, value = normalize(uid)
    if side != "citations" or name not in ("arxiv", "doi"):
        raise ValueError("OpenAlex accepts incoming citations for arxiv: or doi: only")
    doi = ("10.48550/arxiv." if name == "arxiv" else "") + value
    base = "https://api.openalex.org/works"
    seed = fetch(base + "/https://doi.org/" + quote(doi, safe="/"))
    locations = {(row.get("landing_page_url") or "").lower() for row in seed.get("locations", [])}
    published = (seed.get("doi") or "").lower()
    if published != "https://doi.org/" + doi and not (
        name == "arxiv"
        and locations.intersection(
            f"{protocol}://arxiv.org/abs/{value}" for protocol in ("http", "https")
        )
    ):
        raise ValueError("Different DOI returned for " + uid)
    key = seed["id"].split("/")[-1]
    rows, seen, cursor = [], set(), "*"
    total = None
    while cursor:
        if cursor in seen:
            raise ValueError("Repeated OpenAlex cursor")
        seen.add(cursor)
        pause(0.6)
        page = fetch(
            base
            + "?"
            + urlencode(
                {
                    "filter": "cites:" + key,
                    "per_page": 100,
                    "cursor": cursor,
                    "select": "id,doi,title,publication_year",
                }
            )
        )
        if total is None:
            total = page["meta"]["count"]
        for row in page["results"]:
            doi = (row["doi"] or "").removeprefix("https://doi.org/")
            ids = {"DOI": doi} if doi else {}
            if doi.lower().startswith("10.48550/arxiv."):
                ids["ArXiv"] = doi.split(".", 2)[-1]
            rows.append(
                {
                    "openalex": row["id"],
                    "externalIds": ids,
                    "year": row["publication_year"],
                    "title": row["title"],
                }
            )
        if len(rows) >= total:
            break
        cursor = page["meta"].get("next_cursor")
    if len(rows) != total or len({r["openalex"] for r in rows}) != total:
        raise ValueError("Incomplete OpenAlex enumeration")
    return rows


def refresh(ids, sides, provider="s2"):
    # Never replace a good response with a failed, throttled or truncated one.
    failed = []
    for n, (uid, side) in enumerate((u, s) for u in ids for s in sides):
        uid = ":".join(normalize(uid))
        if n:
            time.sleep(1.5)
        try:
            data = (openalex if provider == "openalex" else collect)(uid, side)
        except (OSError, KeyError, ValueError) as err:
            failed.append(uid + " " + side)
            print(uid, side, "unchanged:", err, flush=True)
            if isinstance(err, HTTPError) and err.code == 429:
                raise ValueError(
                    "Throttled. Stopped refresh. Remaining IDs not requested."
                ) from err
            continue
        record = {
            "id": uid,
            "provider": provider,
            "direction": side,
            "at": datetime.now(UTC).isoformat(),
            "rows": data,
        }
        path = cache_file(uid, side, provider)
        path.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            tmp = Path(f.name)
            f.write(gzip.compress(json.dumps(record).encode()))
        tmp.replace(path)
        print(uid, side, len(data), record["at"], flush=True)
    if failed:
        raise ValueError("Incomplete refresh for " + ", ".join(failed))


def updates():
    for path in sorted((HOME / "updates").glob("*.json.gz")):
        yield json.loads(gzip.decompress(path.read_bytes()))
