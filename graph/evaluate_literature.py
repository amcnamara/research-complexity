"""Retrospective known-item probes, not a blinded measurement of relevance."""

import argparse
import json
from time import perf_counter

from knowledge.query import search

# Target ID -> (topic, supporting technique). The pairs were selected after the audit.
TOPICS = {
    "2201.10835": ("polynomial calculus perfect matching", "perfect matching Tseitin"),
    "2506.07700": ("polynomial calculus perfect matching", "perfect matching expander"),
    "2611.07280": (
        "polynomial calculus perfect matching",
        "polynomial calculus degree Nullstellensatz",
    ),
    "1810.08668": (
        "polynomial calculus perfect matching",
        "parity decision tree multiplicative complexity",
    ),
    "1112.0790": ("polynomial calculus perfect matching", "maximum weight matching"),
    "2610.41448": (
        "quantum communication equality",
        "zero error communication equality",
    ),
    "2609.05122": (
        "quantum communication equality",
        "communication complexity entanglement",
    ),
    "1501.01922": ("quantum communication equality", "parallel sum positive operators"),
    "2501.12058": ("SAT affine subspace", "submodular fractional partition"),
    "2612.22834": ("SAT affine subspace", "affine disperser multiplicative complexity"),
    "2612.07480": ("SAT affine subspace", "Boolean nonvanishing flats"),
}
QUALIFIED = {
    "1810.08668": "parity decision tree multiplicative complexity AND gates",
    "2610.41448": "zero error communication equality abstention",
    "2501.12058": "submodular fractional partition rank",
    "2201.10835": "perfect matching Tseitin even order",
    "2612.22834": "affine disperser multiplicative complexity subspace",
    "1501.01922": "parallel sum positive operators harmonic mean",
    "2506.07700": "perfect matching expander lower bounds",
    "1112.0790": "maximum weight matching reduction",
}


def evaluate(**options):
    results = {}
    cache = {}
    for group, cases in (
        ("topic", {uid: pair[0] for uid, pair in TOPICS.items()}),
        ("technique", {uid: pair[1] for uid, pair in TOPICS.items()}),
        ("qualified", QUALIFIED),
    ):
        rows = []
        for uid, query in cases.items():
            if query not in cache:
                start = perf_counter()
                found = search(query, limit=10, **options)
                cache[query] = (found, round(perf_counter() - start, 3))
            found, seconds = cache[query]
            target = "arxiv:" + uid

            def matches(hit):
                return (
                    hit["id"] == target
                    or hit["meta"].get("paper") == target
                    or any(row["id"] == target for row in hit.get("related_hits", ()))
                )

            rank = next((i for i, h in enumerate(found["hits"], 1) if matches(h)), None)
            rows.append(
                dict(
                    query=query,
                    target=target,
                    rank=rank,
                    seconds=seconds,
                    hits=[h["id"] for h in found["hits"]],
                )
            )
        results[group] = dict(
            total=len(rows),
            top5=sum(0 < (r["rank"] or 0) <= 5 for r in rows),
            top10=sum(r["rank"] is not None for r in rows),
            cases=rows,
        )
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="papers")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--semantic", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = evaluate(sources=[args.source], strict=args.strict, semantic=args.semantic)
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        for label, group in data.items():
            print(
                label,
                "top 5:",
                group["top5"],
                "top 10:",
                group["top10"],
                "of",
                group["total"],
            )
