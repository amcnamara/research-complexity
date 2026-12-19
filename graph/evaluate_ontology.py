"""Frozen local Lean top-five diagnostics. No calls to public services and no changes to labels."""

from contextlib import closing
from itertools import islice
from collections import Counter
import json
import subprocess

import search_archive as legacy
from knowledge.store import ROOT, digest
from knowledge.query import search
from knowledge.vectors import VERSION
from knowledge.lean import corpus, rank


def run():
    questions = ROOT / "metrics/lean-search-benchmark/obligations.jsonl"
    cases = [
        c for c in map(json.loads, questions.read_text().splitlines()) if c["scope"] == "local_lean"
    ]
    summary = Counter()
    counts = {}
    displayed = {}
    results = {}
    with closing(legacy.create_index()) as db, corpus() as (taxonomy, indexed, info, entries):
        db.executemany("INSERT INTO docs VALUES(?,?,?,?,?)", entries)
        paths = {r[2].rsplit(":", 1)[0] for r in entries}
        for c in cases:
            q = c["query"]

            def hits(use_vectors):
                result = search(
                    q, kinds=["lean"], current=True, semantic=use_vectors, limit=11, grouped=False
                )
                if use_vectors and result["modes"]["local"] != "lexical + vectors":
                    raise ValueError("build the local vectors")
                return [r["id"][5:] for r in result["hits"] if r["id"].startswith("lean:lean/")][:5]

            old = legacy.ranked_hits(db, legacy.query_expression(q))
            tax = rank(taxonomy, indexed, info, q, True, 80)

            def diverse(rows, per_file=1):
                groups = {}
                for t in rows:
                    groups.setdefault(t.rsplit(":", 1)[0], []).append(t)
                return [uid for group in list(groups.values())[:5] for uid in group[:per_file]]

            rankings = {
                **{method: rows[:5] for method, rows in tax.items()},
                **{
                    method + "_files": diverse(rows)
                    for method, rows in tax.items()
                    if method != "vectors"
                },
                "archive": [r[0] for r in islice(old, 5)],
                "graph_lexical": hits(False),
                "graph_hybrid": hits(True),
            }
            results[c["id"]] = rankings
            # Use only frozen labels, after retrieval. No target path, family or expected name in query.
            if c["kind"] == "ticket":
                outcome = "handoff_file"
                leads = set(c["leads"])
                if not paths & leads:
                    continue

                def hit(row):
                    return any(s.rsplit(":", 1)[0] in leads for s in row)
            elif "control" in c:
                label = c["control"]
                path = label["target"].rsplit(":", 1)[0]
                blob = subprocess.check_output(
                    ["git", "rev-parse", "HEAD:" + path], text=True, cwd=ROOT
                ).strip()
                if label["blob"] != blob:
                    continue
                outcome = label["relation"]

                def hit(row):
                    return label["target"] in row
            else:
                continue
            summary[outcome] += 1
            # Secondary links are visible under each module. Do not count
            # them as five individual first-ranked declarations.
            for mode, rows in tax.items():
                if mode != "vectors" and outcome != "handoff_file":
                    displayed.setdefault(mode, Counter())[outcome] += int(hit(diverse(rows, 5)))
            for mode, row in rankings.items():
                counts.setdefault(mode, Counter())[outcome] += int(hit(row))
    return dict(
        inputs=dict(
            questions=digest(questions), graph=info["digest"], model=VERSION, active=len(indexed)
        ),
        available=summary,
        top5=counts,
        in_five_modules_with_four_secondary_links=displayed,
        ordered=results,
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
