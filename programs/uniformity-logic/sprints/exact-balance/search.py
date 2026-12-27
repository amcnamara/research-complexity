"""Search the local review with the project ontology, isolated from blind search."""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "graph"))
from knowledge import store

# Use a private directory for this process. The main programs snapshot tracks
# origin/main, and unpublished commentary must never be a public search hit.
store.CACHE = store.CACHE / "exact-balance"
from knowledge import query


def build():
    with store.building("programs") as graph:
        for path in sorted(HERE.glob("*.md")):
            for part in path.read_text().split("\n## "):
                head, _, body = part.partition("\n")
                graph.node("note:" + path.stem + ":" + head, "section",
                           head.lstrip("# "), body, locator=str(path.relative_to(ROOT)),
                           status="working note")
        for path in (HERE / "sources.tsv", HERE / "pages.tsv"):
            for line in path.read_text().splitlines()[1:]:
                title, url, info = line.split("\t", 2)
                uid = hashlib.sha256(url.encode()).hexdigest()
                graph.node("lead:" + uid, "lead", title, info,
                           locator=url, status="discovery metadata")
    print(graph.info["nodes"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("terms", nargs="*")
    args = parser.parse_args()
    if args.build:
        build()
    if args.terms:
        result = query.search(" ".join(args.terms), sources=["programs"])
        for row in result["hits"]:
            print(row["title"], row["locator"], sep="\n  ")
    elif not args.build:
        parser.print_help()
