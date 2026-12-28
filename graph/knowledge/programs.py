"""A small, replaceable search shard of published research across all programs."""

import hashlib
import json
import sys
from functools import partial
from pathlib import PurePosixPath

import result_catalogue as cat
from knowledge.store import ROOT, building

# graph/ontology.py is also run directly from outside the root package.
sys.path.insert(0, str(ROOT))
try:
    from research import register
finally:
    sys.path.pop(0)


def version(revision="origin/main"):
    # Historical reviews can depend on metric notes outside the programs tree.
    return (
        cat.git("rev-parse", revision + ":programs", revision + ":metrics", revision + ":harness/programs")
        .decode()
        .splitlines()
    )


def index(graph, files, digest=lambda path: None):
    relations = {
        "uses": "uses",
        "extends": "generalizes",
        "challenges": "compares",
        "reproduces": "tested_by",
    }
    for name, text in files.items():
        path = PurePosixPath(name)
        locator = "programs/" + name
        p = path.parts
        if len(p) == 2 and p[1] == "program.json":
            data = json.loads(text)
            graph.node(
                "program:" + p[0],
                "program",
                data["title"],
                files.get(p[0] + "/README.md", ""),
                locator="programs/" + p[0] + "/README.md",
                status="charter",
                history=data.get("history", []),
            )
        elif len(p) == 2 and p[1] == "OBLIGATIONS.md":
            prefix = f"program:{p[0]}:claim:"
            for claim in register.parse(p[0], text).values():
                key = graph.node(
                    prefix + claim["id"],
                    "obligation",
                    claim["question"],
                    claim["scope"] + "\nRemaining test: " + claim["gap"],
                    locator=locator,
                    status=claim["status"],
                    program=p[0],
                    evidence=claim["evidence"],
                    inputs=claim["inputs"],
                )
                graph.link(key, "part_of", "program:" + p[0], locator)
                for dep in claim["inputs"]:
                    graph.link(
                        key, "needs_input", prefix + dep, locator, grade="proposed"
                    )
        elif (
            len(p) in (2, 4)
            and path.suffix == ".md"
            and path.name not in ("SPRINT.md", "README.md")
        ):
            uid = graph.node(
                "evidence:" + name,
                "evidence",
                path.stem,
                text,
                locator=locator,
                status="program note",
                program=p[0],
            )
            graph.link(uid, "part_of", "program:" + p[0], locator)
        elif len(p) == 4 and p[3] == "sprint.json":
            brief = str(path.with_name("SPRINT.md"))
            uid = graph.node(
                f"plan:{p[0]}:{p[2]}",
                "plan",
                json.loads(text)["title"],
                files[brief],
                locator="programs/" + brief,
                status="plan",
            )
            graph.link(uid, "part_of", "program:" + p[0], locator)
        elif len(p) == 6 and p[5] == "status.json":
            data = json.loads(text)
            uid = graph.node(
                "run:" + p[4], "run", p[4], text, locator=locator, status=data["status"]
            )
            graph.link(uid, "part_of", f"plan:{p[0]}:{p[2]}", locator)
            for item in data["tickets"]:
                key = f"sprint:{p[4]}:{item['id']}"
                result = files.get(f"{path.parent}/results/{item['id']}.json")
                record = json.loads(result) if result else {}
                if record and (
                    record["program"],
                    record["sprint"],
                    record["run"],
                    record["id"],
                ) != (p[0], p[2], p[4], item["id"]):
                    raise ValueError("result has the wrong scope")
                graph.node(
                    key,
                    "finding" if result else "assignment",
                    item["question"],
                    item["test"] + "\n" + (result or ""),
                    tags=" ".join(
                        [*p[:5], item["family"], *record.get("subjects", [])]
                    ),
                    locator=record["evidence"][0] if result else locator,
                    status=register.review_status(record, digest)
                    or record.get("outcome", item["state"]),
                    obligation=record.get("obligation"),
                    run=p[4],
                    family=item["family"],
                    program=p[0],
                    sprint=p[2],
                )
                graph.link(key, "part_of", uid, locator)
                if record.get("obligation"):
                    graph.link(
                        key,
                        "addresses",
                        f"program:{p[0]}:claim:{record['obligation']}",
                        locator,
                    )
                if item["verifies"]:
                    graph.link(
                        key,
                        "reviews",
                        f"sprint:{p[4]}:{item['verifies']}",
                        locator,
                        detail="assignment only",
                    )
                for link in record.get("links", []):
                    rel, target = link.split("=", 1)
                    other = "sprint:" + target.replace("/", ":")
                    src, dst = (other, key) if rel == "reproduces" else (key, other)
                    graph.link(src, relations[rel], dst, locator, detail=link)
        elif len(p) >= 7 and p[3] == "runs" and path.suffix in (".md", ".lean", ".py"):
            uid = graph.node(
                "evidence:" + name,
                "evidence",
                path.name,
                text,
                locator=locator,
                status="published",
                run=p[4],
                program=p[0],
            )
            parent = f"sprint:{p[4]}:{p[6]}" if p[5] == "tickets" else "run:" + p[4]
            graph.link(uid, "documents", parent, locator)


def _source_digest(revision, files, path):
    # cat.blobs decodes the exact Git bytes as UTF-8 without newline conversion.
    if path.startswith("programs/"):
        text = files.get(path.removeprefix("programs/"))
        if text is not None:
            return hashlib.sha256(text.encode("utf-8")).hexdigest()
    # Older reviews also pin metrics and files excluded from the search index.
    if not cat.git("ls-tree", revision, "--", path):
        return None
    return hashlib.sha256(cat.git("show", revision + ":" + path)).hexdigest()


def build():
    with building("programs") as g:
        revision = cat.git("rev-parse", "origin/main").decode().strip()
        trees = version(revision)
        tree = trees[0]
        names = cat.git("ls-tree", "--name-only", "-r", tree).decode().splitlines()
        paths = [
            p
            for p in names
            if p.endswith((".md", ".py", ".lean", "/status.json"))
            or "/results/" in p
            and p.endswith(".json")
        ]
        files = dict(zip(paths, cat.blobs(tree + ":" + p for p in paths), strict=True))
        # Join settings and evidence by relative path at a single revision.
        # Only the public files can satisfy a programs/ evidence digest.
        config_tree = trees[2]
        names = cat.git("ls-tree", "--name-only", "-r", config_tree).decode().splitlines()
        configs = [p for p in names if p.endswith(("/program.json", "/sprint.json"))]
        settings = dict(zip(configs, cat.blobs(config_tree + ":" + p for p in configs), strict=True))
        g.info["program_tree"] = trees
        index(g, settings | files, partial(_source_digest, revision, files))
