"""Offline paper and citation discovery across compressed bulk snapshots."""

import json
import re
from contextlib import closing
from pathlib import Path

from knowledge import scholar_arxiv as archive
from knowledge import scholar_cache as cache
from knowledge import scholar_delta as delta
from knowledge.store import open_readonly, snapshot

NOTICE = (
    "Partial discovery sources: S2AG CS v2 2026-11-10 (CS→CS, citing year ≥2020, "
    "abstracts ≥2018), arXiv 316, Crossref→arXiv 2026-07, selected dated updates. "
    "Coverage varies. A miss cannot establish priority."
)


def register(sub):
    p = sub.add_parser(
        "scholar", help="compact academic graph, all-field arXiv and citation search"
    )
    actions = p.add_subparsers(dest="op", required=True)
    for cmd in ("sync", "check", "status"):
        q = actions.add_parser(cmd)
        q.add_argument("collections", nargs="*", metavar="collection")
    q = actions.add_parser("update-arxiv", help="harvest new and changed public arXiv metadata")
    q.add_argument("--until", help="last UTC date, inclusive (YYYY-MM-DD)")
    q = actions.add_parser("refresh", help="update only the specified public IDs online")
    q.add_argument("ids", nargs="+")
    q.add_argument("--provider", choices=["s2", "openalex"], default="s2")
    q.add_argument("--direction", choices=["citations", "references", "both"], default="citations")
    for cmd in ("find", "show", "cite"):
        q = actions.add_parser(cmd)
        q.add_argument("query", help="words for find, else arxiv:, doi:, s2: or cid:")
        q.add_argument(
            "--limit", type=int, default=15, help="per source, use --all to retrieve all"
        )
        q.add_argument("--all", action="store_true")
        if cmd == "find":
            q.add_argument("--titles", action="store_true", help="quick metadata-only title search")
            q.add_argument("--author", help="case-insensitive author substring")
        if cmd == "cite":
            q.add_argument(
                "--direction", choices=["citations", "references", "both"], default="both"
            )


def query(db, sql, params=()):
    result = db.execute(sql, params)
    keys = [k[0] for k in result.description]
    return [dict(zip(keys, row)) for row in result.fetchall()]


def attach(db, kinds):
    for kind in kinds:
        if kind == "arxiv":
            archive.attach(db)
        else:
            db.read_parquet(cache.inspect(kind)).create_view(kind)


def endpoints(paper):
    ids = paper.get("externalIds") or {}
    return {
        "title": paper.get("title"),
        "year": paper.get("year"),
        "arxiv": ids.get("ArXiv"),
        "doi": ids.get("DOI"),
        "cid": ids.get("CorpusId"),
        "paperid": paper.get("paperId"),
        "openalex": paper.get("openalex"),
    }


def local_matches(text, limit):
    """Preserve hits that exist only within a theorem, code or a working draft."""
    words = re.findall(r"[^\W_]+", text.lower())
    if not words:
        return
    phrase = '"' + " ".join(words) + '"'
    match = " AND ".join('"' + word + '"' for word in dict.fromkeys(words))
    for origin in ("fulltext", "reading", "artifacts", "doi", "papers"):
        path = snapshot(origin)
        if not path.is_file():
            continue
        with closing(open_readonly(path)) as conn:
            count = conn.execute(
                "SELECT count(*) FROM terms WHERE terms MATCH ?", (match,)
            ).fetchone()[0]
            # Prefer literal phrases to scattered terms, with BM25 ordering inside each group.
            rows = conn.execute(
                """SELECT n.id, n.title, n.locator FROM terms JOIN nodes n ON n.n=terms.rowid
                   WHERE terms MATCH ?
                   ORDER BY terms.rowid IN (SELECT rowid FROM terms WHERE terms MATCH ?) DESC,
                            terms.rank, n.id LIMIT ?""",
                (match, phrase, limit or -1),
            )
            yield origin + ".fts", count, [dict(row) for row in rows]


def text_matches(db, text, abstracts=False, author=None, limit=15):
    """AND literal substrings. Keep title and abstract searches independently visible."""
    words = text.lower().split()
    terms = list(dict.fromkeys(words))
    if not terms:
        raise ValueError("Empty query")
    sources = [("arxiv", "title"), ("papers", "title")]
    if abstracts:
        sources += [("arxiv", "abstract"), ("abstracts", "abstract")]
    for source, field in sources:
        table = source
        year = "NULL" if source == "arxiv" else "year"
        cid = "NULL" if source == "arxiv" else "cid"
        condition = " AND ".join(f"contains(lower({field}), ?)" for _ in terms)
        params = terms.copy()
        if field == "abstract":
            # Allow query words to span both fields. Require at least one in the abstract.
            any_word = " OR ".join("contains(lower(abstract), ?)" for _ in terms)
            if source == "abstracts":
                table = f"(SELECT cid, abstract FROM abstracts WHERE {any_word}) a LEFT JOIN papers USING(cid)"
                condition = "TRUE"
            else:
                condition = "(" + any_word + ")"
            if len(terms) > 1:
                condition += " AND " + " AND ".join(
                    "contains(lower(concat_ws(' ', title, abstract)), ?)" for _ in terms
                )
                params.extend(terms)
        if author:
            condition += " AND contains(lower(authors), ?)"
            params.append(author.lower())
        # Rank exact phrases first without throwing out weaker matches. Match punctuation
        # and line breaks between words, including hyphens in mathematical terminology.
        phrase = r"[^\p{L}\p{N}]+".join(re.escape(w) for w in words)
        params.append(r"(^|[^\p{L}\p{N}])" + phrase + r"($|[^\p{L}\p{N}])")
        sql = f"""SELECT title, arxiv, doi, {cid} AS cid, {year} AS published,
                    count(*) OVER () AS total FROM {table} WHERE {condition}
                    ORDER BY regexp_matches(lower({field}), ?) DESC,
                             length(title), title, arxiv, doi, cid"""
        if limit:
            sql += " LIMIT ?"
            params.append(limit)
        rows = query(db, sql, params)
        yield source + "." + field, rows[0]["total"] if rows else 0, rows
    if not author:
        hits = {}
        for entry in delta.updates():
            for obj in entry["rows"]:
                title = obj.get("title") or ""
                if all(word in title.lower() for word in terms):
                    row = endpoints(obj)
                    key = row["paperid"] or row["openalex"] or json.dumps(row)
                    hits[key] = row
        values = sorted(
            hits.values(),
            key=lambda r: (text.lower() not in r["title"].lower(), len(r["title"]), r["title"]),
        )
        yield "updates.title", len(values), values[:limit]


def resolve(db, uid, details=False):
    """Link indexed identifiers. Never infer identity from normalized titles."""
    name, value = delta.normalize(uid)
    ids = {(name, value)}
    if name == "doi" and value.startswith("10.48550/arxiv."):
        ids.add(("arxiv", value.removeprefix("10.48550/arxiv.")))
    records = {}
    seen = set()
    while new := ids - seen:
        seen.update(new)
        for source in ("arxiv", "papers"):
            filters, params = [], []
            for kind, token in sorted(new):
                if source == "arxiv" and kind not in ("arxiv", "doi"):
                    continue
                attr = {"arxiv": "lower(arxiv)", "s2": "paperid", "cid": "cid", "doi": "doi"}[kind]
                filters.append(attr + "=?")
                params.append(int(token) if kind == "cid" else token)
            if not filters:
                continue
            fields = (
                "*"
                if details
                else "title, arxiv, doi" + (", cid, paperid" if source == "papers" else "")
            )
            for row in query(
                db, f"SELECT {fields} FROM {source} WHERE " + " OR ".join(filters), params
            ):
                key = (source, row.get("cid") or row["arxiv"])
                if key in records:
                    continue
                records[key] = dict(row, source=source)
                for field in ("cid", "paperid", "doi", "arxiv"):
                    if row.get(field):
                        ids.add(("s2" if field == "paperid" else field, str(row[field]).lower()))
        # Treat collisions as candidates, never expand chains of conflicting IDs indefinitely.
        if len(ids) > 64:
            raise ValueError("Ambiguous identifier cluster. Inspect individual editions.")
    if details:
        for (source, key), row in records.items():
            if source == "papers":
                row["abstracts"] = [
                    r["abstract"]
                    for r in query(db, "SELECT abstract FROM abstracts WHERE cid=?", [key])
                ]
    return ids, list(records.values())


def links(db, ids, direction):
    incoming = direction == "citations"
    cids = [int(v) for k, v in ids if k == "cid"]
    if cids:
        src, dst = ("cited", "citing") if incoming else ("citing", "cited")
        # Materialize the small matched set first. Without cardinalities the planner can
        # try to build a hash table of all 21.8 million papers even for a single edge.
        keys = ",".join("?" for _ in cids)
        db.execute(
            f"""CREATE OR REPLACE TEMP TABLE related AS
                       SELECT {src} AS seed, {dst} AS cid, influential, intents, copies
                       FROM citations WHERE {src} IN ({keys})""",
            cids,
        )
        sql = """SELECT seed, cid, influential, intents, copies, title, arxiv, doi, year, paperid
                 FROM papers RIGHT JOIN related USING(cid) ORDER BY year DESC, cid, seed"""
        yield "S2AG", query(db, sql)
    attr = "arxiv" if incoming else "doi"
    values = [v for k, v in ids if k == attr]
    if values:
        sql = (
            f"SELECT * FROM crossref WHERE lower({attr}) IN (SELECT unnest(?)) ORDER BY doi, arxiv"
        )
        yield "Crossref", query(db, sql, [values])
    for entry in delta.updates():
        if entry["direction"] == direction and delta.normalize(entry["id"]) in ids:
            yield (
                " ".join((entry["provider"], entry["id"], entry["at"])),
                [endpoints(r) for r in entry["rows"]],
            )


def display(label, total, rows):
    print(f"{label}: showing {len(rows)} of {total}")
    for row in rows:
        print(
            json.dumps(
                {k: v for k, v in row.items() if v is not None and k != "total"},
                ensure_ascii=False,
                default=str,
            )
        )


def run(a):
    kinds = getattr(a, "collections", None) or list(cache.COUNTS)
    if set(kinds) - cache.COUNTS.keys():
        raise ValueError("Choose from " + ", ".join(cache.COUNTS))
    if a.op == "sync":
        return cache.sync(kinds)
    if a.op == "update-arxiv":
        return archive.update(a.until)
    sides = (
        ("citations", "references")
        if getattr(a, "direction", None) == "both"
        else (getattr(a, "direction", None),)
    )
    if a.op == "refresh":
        return delta.refresh(a.ids, sides, a.provider)
    print(NOTICE)
    if a.op in ("status", "check"):
        for kind in kinds:
            if a.op == "status" and not (cache.BASE / kind / "manifest.json").exists():
                print(kind, "unavailable")
                continue
            files = cache.inspect(kind, a.op == "check")
            if a.op == "check":
                with closing(cache.connect()) as db:
                    count = db.execute("SELECT count(*) FROM read_parquet(?)", [files]).fetchone()[
                        0
                    ]
                    if kind == "citations":
                        raw = db.execute(
                            "SELECT sum(copies) FROM read_parquet(?)", [files]
                        ).fetchone()[0]
                        if raw != cache.SOURCE_EDGES:
                            raise ValueError("Citation source count mismatch")
                    if count != cache.COUNTS[kind]:
                        raise ValueError(f"Physical row count mismatch for {kind}: {count}")
            print(
                kind,
                cache.COUNTS[kind],
                "rows",
                sum(Path(f).stat().st_size for f in files),
                "bytes",
            )
            if kind == "arxiv":
                recent = archive.overlay()
                print("arXiv changes through", recent["through"], recent["rows"], "new or updated")
        for row in delta.updates():
            print(row["provider"], row["id"], row["direction"], len(row["rows"]), row["at"])
        return
    limit = None if a.all else a.limit
    with closing(cache.connect()) as db:
        print("arXiv metadata window through", archive.overlay()["through"], flush=True)
        attach(db, ("arxiv", "papers"))
        if a.op == "show" or (a.op == "find" and not a.titles):
            attach(db, ["abstracts"])
        if a.op == "find":
            if not a.titles and not a.author:
                for result in local_matches(a.query, limit):
                    display(*result)
            for result in text_matches(db, a.query, not a.titles, a.author, limit):
                display(*result)
            return
        ids, rows = resolve(db, a.query, a.op == "show")
        display("identifier matches", len(rows), rows[:limit])
        if a.op == "cite":
            attach(db, ("citations", "crossref"))
            for side in sides:
                if not any(k == "cid" for k, _ in ids):
                    print(side, "no S2AG corpus ID resolved")
                for source, matches in links(db, ids, side):
                    display(side + " " + source, len(matches), matches[:limit])
