"""Freeze public references for triage and validate evidence for specific transfers.

A pair is a lead. Assignment metadata alone never grants a review grade.
"""

from collections import Counter, defaultdict
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import re

import result_catalogue as cat
from knowledge.store import HERE, DIMENSIONS, ROOT, encode, snapshot, open_readonly
from search_archive import board_path

PAIRS = HERE / "review-pairs.jsonl"
VERDICTS = HERE / "reviews.jsonl"
SCOPE = (*DIMENSIONS, "output")
OUTCOMES = {"direct", "conditional", "mismatch", "counterexample"}
PIN = re.compile(r"[a-f0-9]{40}:[\w./-]+")
LINE = re.compile(r"(.+)#L([1-9]\d*)(?:-L([1-9]\d*))?")
BOUNDARY = re.compile(
    r"\b(?:unless|fails?|failure|limitation|counterexample|requires?|only if|assuming|remains open|does not|cannot)\b",
    re.I,
)


def propose():
    """From a private board, emit public Git references only. Does not edit the queue."""
    with (
        closing(open_readonly(snapshot("local"))) as db,
        closing(open_readonly(board_path(ROOT))) as board,
    ):
        hashes = defaultdict(set)
        for (uid,) in db.execute("SELECT id FROM nodes WHERE kind='commit'"):
            for n in range(7, 13):
                hashes[uid[7 : 7 + n]].add(uid[7:])

        def revisions(note):
            for key in re.findall(r"\b[a-f0-9]{7,40}\b", note):
                if len(key) == 40:
                    yield key
                elif len(hashes[key]) == 1:
                    yield next(iter(hashes[key]))

        def proof(note, exclude=(), cited=()):
            options = []
            for i, rev in enumerate(dict.fromkeys(revisions(note))):
                if rev in exclude:
                    continue
                rows = db.execute(
                    """SELECT dst FROM edges WHERE src=? AND rel='changed'
                      AND (dst LIKE 'rev:%:branches/%.md' OR dst LIKE 'rev:%:archive/%.md'
                         OR dst LIKE 'rev:%:lean/%.lean') ORDER BY dst""",
                    ("commit:" + rev,),
                )
                for (uid,) in rows:
                    spec = uid[4:]
                    path = spec.split(":", 1)[1]
                    if PIN.fullmatch(spec):
                        options.append(
                            (rev not in cited, path not in note, path.endswith(".lean"), i, spec)
                        )
            return min(options)[-1] if options else None

        pairs = set()
        for r in board.execute("""
          WITH e AS (SELECT ticket, max(seq) AS last FROM events WHERE action='close' GROUP BY ticket)
          SELECT t.handoff AS review,h.handoff AS original,t.test AS question
          FROM tickets t JOIN tickets h ON t.verifies=h.id
          JOIN e a ON t.id=a.ticket JOIN e b ON h.id=b.ticket
          JOIN events x ON x.seq=a.last JOIN events y ON y.seq=b.last
          WHERE t.state='done' AND h.state='done' AND x.owner<>y.owner AND x.owner<>'' AND y.owner<>''
          ORDER BY t.rowid"""):
            review, original = r["review"] or "", r["original"] or ""
            if re.search(
                r"\b(deferred|no mathematical disposition|unclaimed|cancelled)\b", review, re.I
            ):
                continue
            src = proof(original, cited=set(revisions((r["question"] or "") + " " + review)))
            evidence = proof(review, set(revisions(original)))
            if src and evidence and (src, evidence) not in pairs:
                pairs.add((src, evidence))
                yield dict(source=src, comparison=evidence)


def candidates(g, infer):
    rows = [json.loads(line) for line in PAIRS.read_text().splitlines()]
    pins = list(dict.fromkeys(r[k] for r in rows for k in ("source", "comparison")))
    if not all(PIN.fullmatch(p) for p in pins):
        raise ValueError("review pairs need full Git references")
    texts = dict(zip(pins, cat.blobs(pins), strict=True))
    counts = Counter(r["source"] for r in rows)
    for row in rows:
        src, other = row["source"], row["comparison"]
        uid = "candidate:" + sha256(encode(row).encode()).hexdigest()[:20]
        excerpts = {}
        mentions = defaultdict(set)
        for key, spec in row.items():
            excerpt = {}
            for i, line in enumerate(texts[spec].splitlines(), 1):
                if not line.strip():
                    continue
                for dim, tokens in infer(line).items():
                    if tokens:
                        if key == "source":
                            mentions[dim].update(tokens)
                        excerpt.setdefault(dim, i)
                if BOUNDARY.search(line):
                    excerpt.setdefault("boundary", i)
            excerpts[key] = {
                dim: dict(line=i, text=texts[spec].splitlines()[i - 1][:360])
                for dim, i in excerpt.items()
            }
        title = src.split("/")[-1].rsplit(".", 1)[0].replace("-", " ")
        body = "\n".join(dict.fromkeys(x["text"] for x in excerpts["source"].values()))
        g.node(
            uid,
            "candidate",
            title,
            body,
            locator="git:" + src,
            status="pending",
            excerpts=excerpts,
            mentions={k: sorted(v) for k, v in mentions.items()},
            source="rev:" + src,
            comparison="rev:" + other,
            historical=True,
            priority=counts[src],
            basis="Tentative pairing from separate closing owners. Check both statements and independence.",
        )
        for role, spec in row.items():
            g.link(uid, "references", "rev:" + spec, "git:" + spec, grade="inferred", detail=role)
    g.info["triage"] = {"pairs": len(rows), "sources": len(counts)}


def fingerprint(db, uid):
    # Lean signatures can survive proof changes. Bind the whole module as well.
    r = db.execute("SELECT title,body,locator,status,kind,meta FROM nodes WHERE id=?", (uid,)).fetchone()
    if not r and uid.startswith(("arxiv:", "doi:", "lib:", "page:")):
        from knowledge.query import record

        external = record(uid)
        if external:
            # Include version, declaration and pinned archive metadata on public sources.
            return sha256(
                encode(
                    {k: external[k] for k in ("id", "title", "body", "locator", "status", "meta")}
                ).encode()
            ).hexdigest()
    if not r:
        raise ValueError("unknown review endpoint " + uid)
    title, body, locator, status, kind, meta = r
    fields = json.loads(meta)
    values = [uid, title, body, locator, status, fields.get("scope"), fields.get("lean")]
    if kind == "claim":
        from knowledge.store import HERE

        current = json.loads((HERE / "scopes.json").read_text())
        values.append(current.get(uid.split(":")[1]))
        # A changed register may invalidate the receiving statement before refresh.
        # Historical review digests use the register's original logical address.
        values[3] = locator.removeprefix("archive/ledgers/")
        lines = next(cat.blobs([":archive/ledgers/OBLIGATIONS.md"])).splitlines()
        values.append([line for line in lines if line.startswith("| " + uid.split(":")[1] + " |")])
    if kind == "lean":
        values.append(cat.git("rev-parse", ":" + uid.split(":")[1]).decode().strip())
    elif kind in ("note", "case", "section", "result") and not fields.get("historical"):
        path = locator.split("#")[0]
        if path.endswith((".md", ".lean", ".py")):
            values.append(cat.git("rev-parse", ":" + path).decode().strip())
    return sha256(encode(values).encode()).hexdigest()


def draft(db, source, receiver):
    if source == receiver or receiver.startswith(("arxiv:", "doi:", "lib:", "page:")):
        raise ValueError("a source cannot review itself")
    return dict(
        source=source,
        receiver=receiver,
        source_digest=fingerprint(db, source),
        receiver_digest=fingerprint(db, receiver),
        author="",
        reviewer="",
        evidence="",
        basis="transfer",
        verdict="",
        scope={k: "" for k in SCOPE},
        contribution="",
        limit="",
    )


def validate(db, r):
    if not isinstance(r, dict) or not isinstance(r.get("scope"), dict):
        raise ValueError("review needs an object with scope")
    for obj, keys in (
        (
            r,
            (
                "source",
                "receiver",
                "author",
                "reviewer",
                "evidence",
                "basis",
                "verdict",
                "contribution",
                "limit",
            ),
        ),
        (r["scope"], SCOPE),
    ):
        for key in keys:
            if not isinstance(obj.get(key), str) or not obj[key].strip():
                raise ValueError("incomplete review field " + key)
    if (
        r["source"] == r["receiver"]
        or r["receiver"].startswith(("arxiv:", "doi:", "lib:", "page:"))
        or r["author"].strip().casefold() == r["reviewer"].strip().casefold()
    ):
        raise ValueError("separate source and receiver, author and reviewer required")
    if r["basis"] not in {"transfer", "recorded-proof-review"} or r["verdict"] not in OUTCOMES:
        raise ValueError("unknown review basis or verdict")
    location = LINE.fullmatch(r["evidence"])
    if not location or not PIN.fullmatch(location[1]):
        raise ValueError("pin a review by full Git revision, path and #Lline")
    lines = next(cat.blobs([location[1]])).splitlines()
    if not 1 <= int(location[2]) <= int(location[3] or location[2]) <= len(lines):
        raise ValueError("review evidence outside pinned file")
    for key in ("source", "receiver"):
        if fingerprint(db, r[key]) != r.get(key + "_digest"):
            raise ValueError("stale review, renew or retire " + r[key])
    return r


def checked(db, path):
    seen = set()
    for line in Path(path).read_text().splitlines():
        review = validate(db, json.loads(line))
        pair = (review["source"], review["receiver"])
        if pair in seen:
            raise ValueError("adjudicate duplicate reviews " + str(pair))
        seen.add(pair)
        yield review


def import_reviews(g, infer):
    candidates(g, infer)
    counts = Counter()
    for r in checked(g.db, VERDICTS):
        src, dst, loc = r["source"], r["receiver"], r["evidence"]
        uid = "review:" + sha256(encode([src, dst]).encode()).hexdigest()[:20]
        g.node(
            uid, "review", r["contribution"], r["limit"], locator="git:" + loc, status=r["verdict"], **r
        )
        g.link(uid, "reviews", src, loc, grade="reviewed", detail=r["contribution"])
        g.link(uid, "addresses", dst, loc, grade="reviewed", detail=r["limit"])
        counts[r["basis"]] += 1
    g.info["review_basis"] = dict(counts)


def pending(limit):
    with closing(open_readonly(snapshot("local"))) as db:
        for uid, title, raw in db.execute(
            """SELECT id,title,meta FROM nodes
           WHERE kind='candidate' AND NOT EXISTS (SELECT 1 FROM nodes r WHERE r.kind='review'
           AND json_extract(r.meta,'$.source')=json_extract(nodes.meta,'$.source')
           AND r.status IN ('direct','conditional','mismatch','counterexample')
           AND json_extract(r.meta,'$.receiver')=json_extract(nodes.meta,'$.comparison'))
           ORDER BY json_extract(meta,'$.priority') DESC,n DESC LIMIT ?""",
            (limit,),
        ):
            m = json.loads(raw)
            yield dict(
                id=uid,
                title=title,
                source=m["source"],
                comparison=m["comparison"],
                references=m["priority"],
            )
