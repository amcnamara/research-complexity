"""Build pinned, compact local discovery tables. Only sync performs network I/O."""

import fcntl
import hashlib
import json
import shutil
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

from knowledge.sources import ARXIV, checked, download
from knowledge.store import CACHE, SOURCES, digest

HOME = CACHE / "scholar"
BASE = HOME / "2026-11-10-v1"
# Pin the catalogue of (path, byte length, SHA-256) as well as the revision.
PINS = {
    "cs-v2": (
        "zhongshsh/s2ag-2026-11-10-cs-v2",
        "57683bfa8264e21d6f31f921295603c1a6e94347",
        "dd073554e356c6ef9475b2c9716e7623da8c1ef873d428f7fdf12ef1f80e13d0",
    ),
    "crossref": (
        "cometadata/crossref-arxiv-citations",
        "417e40a7e2d4e0ea1517769a0c27ca97a65d794f",
        "da5905a4691e7e025098d12b69dcc0e718083b48733ba577cde2dd5d61d3f3f8",
    ),
}
SOURCE_EDGES = 248263912
COUNTS = {
    "crossref": 5999691,
    "arxiv": 3294281,
    "papers": 21834116,
    "abstracts": 5780932,
    "citations": 124528189,
}
PROJECT = {
    "papers": """SELECT corpusid::UINTEGER AS cid, paperid, title, year, publicationdate,
                  venue, arxiv, lower(doi) AS doi, dblp, acl, authors, cs_source,
                  citationcount, referencecount FROM input""",
    "citations": """SELECT citing::UINTEGER AS citing, cited::UINTEGER AS cited,
                     influential, intents FROM input ORDER BY cited, citing""",
    "abstracts": "SELECT corpusid::UINTEGER AS cid, abstract FROM input",
    "crossref": """SELECT arxiv_id AS arxiv, lower(b.doi) AS doi,
                      list_distinct(list_transform(b.matches, lambda m: m.provenance)) AS provenance
                      FROM (SELECT arxiv_id, unnest(cited_by) AS b FROM input)""",
    "arxiv": """SELECT id AS arxiv, title, authors, lower(doi) AS doi, categories,
                abstract, comments, update_date, versions[-1].version AS version FROM input""",
}


def connect():
    import duckdb

    return duckdb.connect(
        config={
            "threads": 4,
            "memory_limit": "3GB",
            "max_temp_directory_size": "2GB",
            "autoload_known_extensions": False,
            "autoinstall_known_extensions": False,
        }
    )


def reserve():
    if shutil.disk_usage(HOME).free < 20 * 2**30:
        raise ValueError("Less than 20 GiB available. Sync paused. Existing snapshots preserved.")


def sources(name, online):
    repo, rev, expected = PINS[name]
    path = HOME / (name + ".json")
    if not path.exists() and online:
        download(
            f"https://huggingface.co/api/datasets/{repo}/revision/{rev}?blobs=true",
            path,
            max_bytes=5_000_000,
        )
    meta = json.loads(path.read_text())
    entries = sorted(
        (x["rfilename"], x["size"], x["lfs"]["sha256"])
        for x in meta["siblings"]
        if x["rfilename"].startswith(("data/citations/", "data/papers/", "data/abstracts/"))
        or x["rfilename"] == "data/all.parquet"
    )
    if (
        meta["sha"] != rev
        or meta["id"] != repo
        or hashlib.sha256(json.dumps(entries).encode()).hexdigest() != expected
    ):
        raise ValueError("Unexpected catalogue for " + repo)
    return [
        (HOME / fn, f"https://huggingface.co/datasets/{repo}/resolve/{rev}/{fn}", n, sha)
        for fn, n, sha in entries
    ]


def compact(db, kind, src, dst):
    if kind == "arxiv":
        db.read_json(
            str(src),
            format="newline_delimited",
            columns={
                "id": "VARCHAR",
                "title": "VARCHAR",
                "authors": "VARCHAR",
                "doi": "VARCHAR",
                "categories": "VARCHAR",
                "abstract": "VARCHAR",
                "comments": "VARCHAR",
                "update_date": "VARCHAR",
                "versions": "STRUCT(version VARCHAR)[]",
            },
        ).create_view("input", replace=True)
    else:
        db.read_parquet(str(src)).create_view("input", replace=True)
    tmp = dst.with_suffix(".tmp")
    try:
        count = db.execute(
            f"COPY ({PROJECT[kind]}) TO ? (FORMAT PARQUET, COMPRESSION ZSTD, COMPRESSION_LEVEL 5)",
            [str(tmp)],
        ).fetchone()[0]
        if (
            not count
            or db.execute("SELECT count(*) FROM read_parquet(?)", [str(tmp)]).fetchone()[0] != count
        ):
            raise ValueError(f"Invalid output for {src.name}")
        tmp.replace(dst)
        return {"file": dst.name, "rows": count, "bytes": dst.stat().st_size, "sha256": digest(dst)}
    finally:
        db.execute("DROP VIEW IF EXISTS input")
        tmp.unlink(missing_ok=True)


def atomic_json(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, sort_keys=True))
    tmp.replace(path)


def valid(root, part):
    path = root / part["file"]
    return (
        path.is_file() and path.stat().st_size == part["bytes"] and digest(path) == part["sha256"]
    )


def archive(db, root, online):
    from knowledge.sources import fetch

    src = SOURCES / ARXIV
    if not src.exists() and online:
        fetch(["papers"])
    checked(src)
    with zipfile.ZipFile(src) as z, z.open("arxiv-metadata-oai-snapshot.json") as stream:
        i = 0
        while lines := stream.readlines(64 * 2**20):
            reserve()
            with tempfile.NamedTemporaryFile(dir=root, suffix=".jsonl") as out:
                out.writelines(lines)
                out.flush()
                part = compact(db, "arxiv", Path(out.name), root / f"arxiv-{i}.parquet")
            if part["rows"] != len(lines):
                raise ValueError("Dropped arXiv records")
            yield part
            i += 1


def partitions(db, root, kind, online):
    items = sources("crossref" if kind == "crossref" else "cs-v2", online)
    items = [item for item in items if kind == "crossref" or item[0].parent.name == kind]

    def get(item):
        src, url, size, sha = item
        out = root / src.name
        receipt = out.with_suffix(".json")
        if receipt.exists():
            meta = json.loads(receipt.read_text())
            if meta["source"] == sha and valid(root, meta):
                return meta
        reserve()
        if not online and not src.is_file():
            raise ValueError("Missing local partition " + src.name)
        download(url, src, sha, max_bytes=size)
        return src, out, receipt, sha

    # Bound in-flight source files. Discard each raw shard only after verifying its compact copy.
    with ThreadPoolExecutor(4) as pool:
        for start in range(0, len(items), 4):
            for item in pool.map(get, items[start : start + 4]):
                if isinstance(item, dict):
                    yield item
                    continue
                src, out, receipt, sha = item
                part = dict(compact(db, kind, src, out), source=sha)
                atomic_json(receipt, part)
                src.unlink()
                yield part
            if start % 40 == 0:
                print(kind, min(start + 4, len(items)), "/", len(items), flush=True)


def pack_citations(db, root, parts):
    """Group exact directed pairs across source files without a corpus-sized hash table."""
    files = [str(root / part["file"]) for part in parts]
    reserve()
    with tempfile.TemporaryDirectory(dir=root) as work:
        db.execute("SET preserve_insertion_order=false")
        db.execute(
            """COPY (SELECT *, cited % 64 AS bucket FROM read_parquet(?))
                   TO ? (FORMAT PARQUET, PARTITION_BY (bucket), COMPRESSION SNAPPY)""",
            [files, work],
        )
        output = []
        for i in range(64):
            src = str(Path(work) / f"bucket={i}" / "*.parquet")
            dst = root / f"edges-{i:02}.parquet"
            query = """COPY (SELECT citing, cited, influential, intents, count(*)::UINTEGER AS copies
                       FROM read_parquet(?) GROUP BY ALL ORDER BY cited, citing)
                       TO ? (FORMAT PARQUET, COMPRESSION ZSTD, COMPRESSION_LEVEL 5)"""
            db.execute(query, [src, str(dst)])
            count, unique, raw = db.execute(
                """SELECT count(*),count(distinct(citing,cited)),sum(copies)
                                               FROM read_parquet(?)""",
                [str(dst)],
            ).fetchone()
            if count != unique:
                raise ValueError("Conflicting labels on repeated citation pairs")
            output.append(
                {
                    "file": dst.name,
                    "rows": count,
                    "source_rows": raw,
                    "bytes": dst.stat().st_size,
                    "sha256": digest(dst),
                }
            )
        if sum(part["source_rows"] for part in output) != SOURCE_EDGES:
            raise ValueError("Citation grouping lost source rows")
        return output


def publish_citations(db, root, parts):
    if sum(p["rows"] for p in parts) != SOURCE_EDGES:
        raise ValueError("Incomplete citation input")
    packed = pack_citations(db, root, parts)
    if sum(p["rows"] for p in packed) != COUNTS["citations"]:
        raise ValueError("Unexpected distinct citation count")
    atomic_json(root / "sources.json", parts)
    atomic_json(root / "manifest.json", packed)
    inspect("citations", verify=True)
    for part in parts:
        path = root / part["file"]
        if path.name.startswith(("part-", "added-")) and valid(root, part):
            path.unlink()
            path.with_suffix(".json").unlink(missing_ok=True)
    return packed


def inspect(kind, verify=False):
    root = BASE / kind
    path = root / "manifest.json"
    if not path.is_file():
        raise ValueError(f"Incomplete {kind}. Run scholar sync {kind}.")
    data = json.loads(path.read_text())
    if sum(p["rows"] for p in data) != COUNTS[kind] or len({p["file"] for p in data}) != len(data):
        raise ValueError("Incomplete row count or repeated partition for " + kind)
    for p in data:
        if (
            Path(p["file"]).name != p["file"]
            or (root / p["file"]).stat().st_size != p["bytes"]
            or (verify and not valid(root, p))
        ):
            raise ValueError("Corrupt partition " + p["file"])
    return [str(root / p["file"]) for p in data]


def sync(kinds, online=True):
    BASE.mkdir(parents=True, exist_ok=True)
    with (BASE / "sync.lock").open("a") as lock, closing(connect()) as db:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for kind in kinds:
            root = BASE / kind
            root.mkdir(exist_ok=True)
            path = root / "manifest.json"
            if path.exists():
                inspect(kind, verify=True)
                continue
            parts = list(
                archive(db, root, online) if kind == "arxiv" else partitions(db, root, kind, online)
            )
            if kind == "citations":
                parts = publish_citations(db, root, parts)
                print(kind, COUNTS[kind], "distinct pairs", flush=True)
                continue
            total = sum(p["rows"] for p in parts)
            if total != COUNTS[kind]:
                raise ValueError(f"{kind} expected {COUNTS[kind]} rows, received {total}")
            atomic_json(path, parts)
            print(kind, total, sum(p["bytes"] for p in parts), "bytes", flush=True)
