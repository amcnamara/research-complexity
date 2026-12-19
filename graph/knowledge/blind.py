"""Offline pooled applicability review. Keep the issue key away from the reviewer."""

from collections import Counter
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import random
import re
import secrets

import result_catalogue as cat
from knowledge.query import record, search, names
from knowledge.store import ROOT, encode, open_readonly, manifest, snapshot
from knowledge.transfer import resolve

CONTROLS = ROOT / "metrics/lean-search-benchmark/obligations.jsonl"
# Exclude private tickets, assignment history, draft cards, reviews and audit reports.
KINDS = ("lean", "note", "decision", "result", "paper", "page", "passage")
VERDICTS = ("direct", "conditional", "near_miss", "irrelevant", "abstain")


def scrub(text):
    """Remove explicit source metadata, leaving enough mathematical content to judge."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(
        r"https?://\S+|(?:arxiv|doi):\S+|\b[0-9a-f]{9,40}\b|\br\d{3,6}\b", "[ref]", text, flags=re.I
    )
    return re.sub(r"(?:branches|archive|experiments|lean|metrics)/[\w./#-]+", "[source]", text)


def excerpt(row):
    if row["kind"] not in KINDS:
        raise ValueError("ineligible document kind " + row["kind"])
    if row["kind"] == "lean":
        # Indexed statements may have a docstring appended on the next line.
        text = re.split(r"\n(?=\S)", row["body"], 1)[0]
        text = re.sub(
            r"^((?:private |protected |noncomputable )*(?:theorem|lemma|def|abbrev))\s+\S+",
            r"\1 candidate",
            text,
        )
    else:
        text = row["body"][:2200] or row.get("title", "")
    if not text.strip():
        raise ValueError("empty review excerpt " + row["id"])
    return scrub(text)


def controls():
    for q in map(json.loads, CONTROLS.read_text().splitlines()):
        c = q.get("control")
        if not c or q["scope"] != "local_lean":
            continue
        path = c["target"].rsplit(":", 1)[0]
        if cat.git("rev-parse", ":" + path).decode().strip() != c["blob"]:
            raise ValueError("stale practice control " + path)
        yield dict(query=q["query"], targets=["lean:" + c["target"]], reference=c["relation"])


def checked_key(key):
    data = {k: v for k, v in key.items() if k != "batch"}
    if key.get("batch") != sha256(encode(data).encode()).hexdigest():
        raise ValueError("private key has changed")
    return key


def issue(cases=None, *, limit=3, sources=None, semantic=False):
    """Pool top k before seeing any judgments. Optional independent targets detect mutual misses."""
    practice = cases is None
    if practice:
        cases = controls()
    versions = {}
    for name in names(sources):
        with closing(open_readonly(snapshot(name))) as db:
            versions[name] = manifest(db)["digest"]
    rows = []
    seen = set()
    for case in cases:
        query = case["query"].strip()
        uid = resolve(case["receiver"]) if not practice else None
        if not query or (query, uid) in seen:
            raise ValueError("empty or duplicate question")
        seen.add((query, uid))
        pool = dict.fromkeys(case.get("targets", []))
        rankings = {}
        endorsed = set()
        scope = {}
        if not practice:
            target = record(uid)
            if not target or not target["meta"].get("scope"):
                raise ValueError("a registered receiver with scope is required")
            scope = target["meta"]["scope"]
            for method, receiver in (("baseline", None), ("receiver", uid)):
                result = search(
                    query,
                    sources=sources,
                    kinds=KINDS,
                    current=True,
                    semantic=semantic,
                    receiver=receiver,
                    separate=bool(receiver),
                    limit=limit + 1,
                )
                hits = [r["id"] for r in result["hits"] if r["id"] != uid][:limit]
                endorsed.update(
                    r["id"]
                    for r in result["hits"]
                    if r.get("assessment", {}).get("state") == "direct" and r["id"] in hits
                )
                rankings[method] = hits
                pool.update(dict.fromkeys(hits))
        if not pool or uid in pool:
            raise ValueError("empty candidate pool or circular target")
        for candidate in pool:
            source = record(candidate)
            if not source:
                raise ValueError("unknown candidate " + candidate)
            card = dict(
                token=secrets.token_hex(12),
                question=scrub(query),
                requirements=scope,
                statement=excerpt(source),
            )
            ranks = {
                method: ids.index(candidate) + 1 for method, ids in rankings.items() if candidate in ids
            }
            item = dict(
                card=card,
                source=candidate,
                location=source["locator"],
                receiver=uid,
                source_digest=sha256(encode(source).encode()).hexdigest(),
                ranks=ranks,
                marked_direct=candidate in endorsed,
            )
            if practice:
                item["reference"] = case["reference"]
            rows.append(item)
    if not rows:
        raise ValueError("no questions supplied")
    random.SystemRandom().shuffle(rows)
    data = dict(practice=practice, limit=limit, versions=versions, semantic=semantic, rows=rows)
    return dict(data, batch=sha256(encode(data).encode()).hexdigest())


def packet(key):
    # Explicit allowlist. Do not expose labels, target IDs, origin or rankings.
    checked_key(key)
    cases = [
        {k: r["card"][k] for k in ("token", "question", "requirements", "statement")}
        for r in key["rows"]
    ]
    return dict(
        batch=key["batch"],
        practice=key["practice"],
        cases=cases,
        allowed=VERDICTS,
        instructions="Assess the stated use. Give the first unmet premise or the justification. Abstain for a recognized source or insufficient context.",
        reviewer="",
        independent=False,
        responses=[dict(token=c["token"], verdict="", reason="") for c in cases],
    )


def read_answers(key, answers):
    if (
        answers["batch"] != key["batch"]
        or not answers["reviewer"].strip()
        or answers["independent"] is not True
    ):
        raise ValueError("matching batch, reviewer and attested independence required")
    given = {}
    for row in answers["responses"]:
        token = row["token"]
        if token in given or row["verdict"] not in VERDICTS or not row["reason"].strip():
            raise ValueError("duplicate token, unknown verdict or missing reason")
        given[token] = row["verdict"]
    if set(given) != {r["card"]["token"] for r in key["rows"]}:
        raise ValueError("missing or extraneous token")
    return given


def score(key, responses):
    checked_key(key)
    answers = [read_answers(key, review) for review in responses]
    people = {r["reviewer"].strip().casefold() for r in responses}
    if not answers or len(answers) != len(people):
        raise ValueError("supply distinct reviewers")
    counts = Counter()
    labels = {}
    for row in key["rows"]:
        token = row["card"]["token"]
        votes = {a[token] for a in answers}
        verdict = next(iter(votes)) if len(votes) == 1 else "disagreement"
        labels[token] = verdict
        counts[verdict] += 1
    out = dict(
        practice=key["practice"],
        reviewers=len(answers),
        judgments=dict(counts),
        excluded=[token for token, v in labels.items() if v in ("disagreement", "abstain")],
    )
    if key["practice"]:
        ref = Counter()
        for row in key["rows"]:
            label = labels[row["card"]["token"]]
            if label in ("disagreement", "abstain"):
                continue
            ref["reference_" + row["reference"]] += 1
            ref["correct"] += label == row["reference"]
            ref["false_direct"] += label == "direct" and row["reference"] != "direct"
            ref["missed_direct"] += label != "direct" and row["reference"] == "direct"
        out["practice_only"] = dict(ref)
        return out
    out["note"] = (
        "Direct reuse only. Recall is relative to the judged pool including any added targets. Conditional uses are separate."
    )
    # A ranked suggestion alone carries no applicability verdict.
    direct_calls = Counter(labels[r["card"]["token"]] for r in key["rows"] if r["marked_direct"])
    out["marked_direct"] = dict(
        judgments=dict(direct_calls),
        false_endorsements=sum(direct_calls[k] for k in ("conditional", "near_miss", "irrelevant")),
    )
    for method in ("baseline", "receiver"):
        kept = Counter()
        missed = []
        for row in key["rows"]:
            token = row["card"]["token"]
            v = labels[token]
            if method in row["ranks"]:
                kept[v] += 1
            elif v == "direct":
                missed.append(token)
        judged = sum(kept[k] for k in VERDICTS if k != "abstain")
        out[method] = dict(
            returned=dict(kept),
            missed_direct=missed,
            direct_precision=kept["direct"] / judged if judged else None,
            pool_recall=kept["direct"] / counts["direct"] if counts["direct"] else None,
            false_direct_if_accepted=judged - kept["direct"],
        )
    return out


def run(a):
    if a.action == "blind-issue":
        rows = list(map(json.loads, Path(a.cases).read_text().splitlines())) if a.cases else None
        return issue(rows, limit=a.limit, sources=a.source, semantic=a.semantic)
    key = json.loads(Path(a.key).read_text())
    if a.action == "blind-packet":
        return packet(key)
    return score(key, [json.loads(Path(p).read_text()) for p in a.responses])
