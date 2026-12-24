"""A small, replaceable search shard of published research across all programs."""

import json
from pathlib import PurePosixPath

import result_catalogue as cat
from knowledge.store import building


def version():
    return cat.git("rev-parse", "origin/main:programs").decode().strip()


def index(graph, files):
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
                    status=record.get("outcome", item["state"]),
                    run=p[4],
                    family=item["family"],
                    program=p[0],
                    sprint=p[2],
                )
                graph.link(key, "part_of", uid, locator)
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


def build():
    with building("programs") as g:
        tree = version()
        names = cat.git("ls-tree", "--name-only", "-r", tree).decode().splitlines()
        paths = [
            p
            for p in names
            if p.endswith(
                (".md", ".py", ".lean", "/status.json", "/program.json", "/sprint.json")
            )
            or "/results/" in p
            and p.endswith(".json")
        ]
        files = dict(zip(paths, cat.blobs(tree + ":" + p for p in paths), strict=True))
        g.info["program_tree"] = tree
        index(g, files)
