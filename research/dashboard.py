"""Build the program-aware research atlas from the preserved historical graph."""

import argparse
import csv
import json
import os
import re
from copy import deepcopy
from pathlib import Path

if __package__:
    from . import dashboard_history, register
else:
    import dashboard_history
    import register


def read(path):
    return json.loads(path.read_text())


def program_status(program, runs):
    """The dashboard's editorial status never opens or closes a board."""
    if any(r["status"] in ("accepting", "draining") for r in runs):
        return "active"
    if program.get("status") in ("archived", "stopped"):
        return program["status"]
    if any(r["run"] for r in runs):
        return "paused"
    return "planned"


def report_title(path, run):
    """Prefer a substantive heading. Many meeting notes only have a timestamp."""
    suffix = re.sub(r"^\d{4}-\d\d-\d\d-\d{6}-", "", path.stem)
    special = {"startup": "Opening questions", "cutoff": "Cutoff review", "closeout": "Final review"}
    if suffix in special:
        return special[suffix]
    with path.open(encoding="utf-8") as source:
        title = next((s[2:].strip() for s in source if s.startswith("# ")), "")
    if run and run in title:
        title = title.split(run, 1)[1].strip(" ·—:-")
    if not title or re.match(r"^\d", title) or " UTC" in title:
        title = suffix.replace("-", " ")
    return title[:1].upper() + title[1:]


def assignment_text(question, formulas):
    """Backfill inline math only in legacy, plain-text assignment statements."""
    if "$" in question or r"\(" in question or r"\[" in question:
        return question
    # Match whole excerpts in one pass so e.g. P(x) cannot split a longer
    # identity, or change the LaTeX introduced by another replacement.
    alternatives = "|".join(re.escape(s) for s in sorted(formulas, key=len, reverse=True))
    return re.sub(
        rf"(?<!\w)(?:{alternatives})(?!\w)",
        lambda match: formulas[match[0]],
        question,
    )


def collect(root, live=None):
    runs = []
    programs = []
    live = live or {}
    # Reviewed display text for historical tickets, keyed by run and ticket.
    # Apply it only to the atlas, never to the board or the pinned evidence.
    presentation = root / "research/dashboard.descriptions.json"
    display = read(presentation) if presentation.is_file() else {}
    descriptions = display.get("descriptions", {})
    labels = display.get("labels", {})
    assignments = display.get("assignmentMath", {})
    # Missing settings in a sparse checkout must not silently drop a whole run.
    unlisted = {
        status.parents[2]
        for status in root.glob("programs/*/sprints/*/runs/*/status.json")
    }
    for manifest in sorted(root.glob("harness/programs/*/program.json")):
        program = read(manifest)
        program["id"] = manifest.parent.name
        records = root / "programs" / program["id"]
        program["claims"] = register.load(records)
        program["notes"] = {
            label: str((records / name).relative_to(root))
            for label, name in (
                ("Program overview", "README.md"),
                ("Current evidence", "STATE.md"),
                ("Frontier", "FRONTIER.md"),
                ("Strategy", "STRATEGY.md"),
                ("Proof register", "OBLIGATIONS.md"),
            )
            if (records / name).is_file()
        }
        programs.append(program)
        for brief in sorted(manifest.parent.glob("sprints/*/sprint.json")):
            spec = read(brief)
            path = records / "sprints" / brief.parent.name
            unlisted.discard(path)
            questions = dict(
                re.findall(
                    r"^\| \d+ · ([A-Z0-9_]+) \| ([^|]+) \|",
                    (path / "SPRINT.md").read_text(),
                    re.MULTILINE,
                )
            )
            saved = {
                p.parent.name: read(p) for p in sorted(path.glob("runs/*/status.json"))
            }
            for key, row in live.items():
                if (row["program"], row["sprint"]) == (program["id"], path.name):
                    # A live board's as_of is the time of the read, even for old runs.
                    published = saved.get(key, {}).get("as_of")
                    saved[key] = deepcopy(row)
                    saved[key]["updated"] = published or row.get("start")
            if not saved:
                saved[""] = {
                    "status": "planned",
                    "roles": spec["roles"],
                    "run": "",
                    "tickets": [
                        {
                            "family": role,
                            "id": role,
                            "state": "planned",
                            "question": questions.get(role, "See sprint brief"),
                        }
                        for role in spec["roles"]
                    ],
                }
            for key, snapshot in saved.items():
                base = path / "runs" / key
                snapshot.update(
                    program=program["id"],
                    sprint=path.name,
                    title=spec["title"],
                    progress=display.get("progress", {}).get(key),
                    brief=str((path / "SPRINT.md").relative_to(root)),
                    groups=spec.get("groups", {}),
                    directions=spec.get("directions", {}),
                    hours=[spec["admission_hours"], spec["review_hours"]],
                    reports=[
                        str(p.relative_to(root))
                        for p in sorted(base.glob("reports/*.md"))
                    ],
                )
                snapshot["reportTitles"] = {
                    path: report_title(root / path, key) for path in snapshot["reports"]
                }
                for t in snapshot["tickets"]:
                    t["basis"] = spec.get("starting_points", {}).get(t["family"], {})
                    source = base / "results" / (t["id"] + ".json")
                    if key and t["state"] == "done" and source.is_file():
                        result = read(source)
                        t.update(result)
                        t["warning"] = register.review_status(
                            result, lambda path: register.file_digest(root, path)
                        )
                    t["key"] = (key or program["id"] + "/" + path.name) + "/" + t["id"]
                    t["edges"] = list(t.get("links", []))
                    if t.get("verifies"):
                        t["edges"].append(f"reviews={key}/{t['verifies']}")
                by_id = {t["id"]: t for t in snapshot["tickets"]}
                for t in snapshot["tickets"]:
                    t.setdefault(
                        "obligation",
                        register.default_obligation(
                            spec.get("obligations", {}), t, by_id
                        ),
                    )
                    # An unannotated rotation inherits the research question,
                    # never another ticket's mathematical statement.
                    claim = program["claims"].get(t["obligation"], {}) if key else {}
                    t["description"] = (
                        t.get("description")
                        or descriptions.get(t["key"])
                        or claim.get("question")
                        or questions.get(t["family"])
                        or t["family"]
                    )
                    if t.get("summary") and t["key"] in labels:
                        t["label"] = labels[t["key"]]
                    if formulas := assignments.get(t["key"]):
                        t["displayQuestion"] = assignment_text(t["question"], formulas)
                if key in live:
                    dates = [snapshot["updated"]]
                    if snapshot["status"] == "ended":
                        dates.append(snapshot.get("review"))
                    if snapshot["status"] == "paused":
                        dates.append(snapshot.get("pause_at"))
                    dates.extend(t.get(k) for t in snapshot["tickets"]
                                 for k in ("claimed_at", "checkpoint_at", "published"))
                    snapshot["updated"] = max(filter(None, dates), default=None)
                runs.append(snapshot)
        program["status"] = program_status(
            program, [r for r in runs if r["program"] == program["id"]]
        )
    if unlisted:
        missing = ", ".join(str(p.relative_to(root)) for p in sorted(unlisted))
        raise ValueError(f"missing harness settings for published sprints: {missing}")
    programs.sort(key=lambda program: program.get("order", 100))
    return {"programs": programs, "runs": runs, "externalCommits": display.get("externalCommits", {})}


def earlier_work(root, runs):
    """Bundle each Markdown starting point once, including for offline reading."""
    sources = {}
    for run in runs:
        for ticket in run["tickets"]:
            for path in ticket["basis"].values():
                if path in sources or Path(path).suffix.lower() not in (
                    ".md",
                    ".markdown",
                ):
                    continue
                source = root / path
                if Path(path).is_absolute() or not source.resolve().is_relative_to(
                    root.resolve()
                ):
                    raise ValueError(
                        f"Invalid starting point outside the checkout: {path}"
                    )
                sources[path] = source.read_text(encoding="utf-8")
    return sources


def highlights(root, sources, *, ticket_keys=None):
    """Validate the editorial selection and reuse the offline Markdown reader."""
    manifest = root / "research/dashboard.highlights.json"
    if not manifest.exists():
        return []
    rows = read(manifest)
    ids = set()
    for row in rows:
        key = row["id"]
        if key in ids or not re.fullmatch(r"[a-z0-9-]+", key):
            raise ValueError(f"Invalid or duplicate highlight: {key}")
        ids.add(key)
        for field in ("field", "title", "result", "importance", "scope", "review",
                      "priority", "next", "files"):
            if not row.get(field):
                raise ValueError(f"Missing {field} in highlight {key}")
        if bool(row.get("decision")) == bool(row.get("ticket")):
            raise ValueError(f"Expected one decision or ticket in highlight {key}")
        if "ticket" in row:
            if ticket_keys is None:
                ticket_keys = {t["key"] for r in collect(root)["runs"] for t in r["tickets"]}
            if row["ticket"] not in ticket_keys:
                raise ValueError(f"Unknown ticket in highlight {key}")
        for flag in ("featured", "starred"):
            if flag in row and not isinstance(row[flag], bool):
                raise ValueError(f"Invalid {flag} flag in highlight {key}")
        if "draft" in row and ("paper" not in row or row["draft"] not in
                               ("provisional", "attribution")):
            raise ValueError(f"Invalid draft status in highlight {key}")
        if "question" in row:
            label, url = row["question"]
            if not label or not url.startswith("https://"):
                raise ValueError(f"Invalid question in highlight {key}")
        paths = list(row["files"].values())
        if "paper" in row:
            if not re.fullmatch(r"preprints/[A-Za-z0-9_-]+\.pdf", row["paper"]):
                raise ValueError(f"Invalid preprint in highlight {key}")
            # A manuscript and a checked proof have separate review histories.
            if "draft" not in row and not row["files"].get("Attribution review", "").endswith(".md"):
                raise ValueError(f"Missing preprint attribution review in highlight {key}")
            paths.append(row["paper"])
        for path in paths:
            source = root / path
            if (Path(path).is_absolute() or not source.resolve().is_relative_to(root.resolve())
                    or not source.is_file()):
                raise ValueError(f"Invalid highlight artifact: {path}")
            if source.suffix == ".md" and path not in sources:
                sources[path] = source.read_text(encoding="utf-8")
    return rows


def catalogue(root):
    """Include every family, even when a note never became a tree decision."""
    directory = root / "catalogue"
    if not directory.exists():
        return []
    rows = {}
    with (directory / "families.tsv").open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            number = row["family"]
            page = (int(number) - 1) // 10 * 10 + 1
            rows[number] = [
                row["title"],
                f"catalogue/results/{page:03d}.md#result-{number}",
                [],
            ]
    with (directory / "members.tsv").open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            rows[row["family"]][2].append(row["record"])
    return list(rows.values())


def replace_once(text, marker, replacement):
    if text.count(marker) != 1:
        raise ValueError("Unexpected atlas template at " + marker[:70])
    return text.replace(marker, replacement, 1)


def atlas_script(script, data):
    # Keep the original evidence viewer, route names and old proof paths.
    render_md = "element.innerHTML=markdown.renderer.render(tokens,markdown.options,env);"
    script = replace_once(script, render_md, render_md + "\n linkMarkdownCommits(element);")
    script = replace_once(script, "findingText(e.reason)", "prose(e.reason)")
    for field in ("body", "e.note", "e.title"):
        script = replace_once(script, f"esc(plain({field}))", f"prose(plain({field}))")
    # A commit always opens its GitHub revision. Give the original reader or
    # source file its own link so deep links to individual passages still work.
    script = replace_once(
        script, "link(env.revision.slice(0,12),source)",
        "snapshotLinks(env.revision,report?null:source)",
    )
    script = replace_once(
        script, "link('Snapshot at '+rev.slice(0,10),snapshot)",
        "link('Read snapshot',snapshot)+' · '+commitLink(rev)",
    )
    script = replace_once(
        script, "link(rev.slice(0,12),gitUrl(rev,path))",
        "snapshotLinks(rev,gitUrl(rev,path))",
    )
    script = replace_once(script, "link(rev.slice(0,10),gitUrl(rev,p))", "commitLink(rev)")
    script = replace_once(
        script,
        """if(graphObserver){graphObserver.disconnect();graphObserver=null;}
 if(h==='tree')treeHome();
 else if(h==='connections')connectionsHome();""",
        """if(view==='tree')researchTree(id);
 else if(view==='connections'){location.replace(legacyTreeHref(id,suffix.join('/')));return}
 else if(view==='highlights')researchHighlights(id);
 else if(view==='proof-paths'||view.startsWith('proof-paths?'))programPaths(id,suffix[0]);
 else if(view==='earlier')earlierUI(id,suffix[0]);
 else if(view==='work')workDetail(h.slice(5));
 else if(view==='investigation')investigation(h.slice(14));""",
    )
    script = replace_once(
        script, "if(g===gen)typesetProse(area);",
        "if(g===gen){typesetProse(area);markPage(view)}",
    )
    script = replace_once(
        script,
        "if(h==='proof-paths')proofPathsUI();",
        "if(view==='proof-history')proofPathsUI(id);",
    )
    script = replace_once(
        script,
        "else if(h==='archive')archiveHome();",
        """else if(h.split('?')[0]==='archive')archiveHome();
 else if(view==='archive'&&['topics','program','sprint'].includes(id)){
  archiveHome(id,suffix.join('/').split('?')[0]);
 }""",
    )
    # The frozen atlas has a separate homepage for each generation of records.
    # Reuse its detail readers, but send all records through the same index.
    start = script.index("function archiveHome(){")
    end = script.index("function proofPathsUI(){", start)
    script = script[:start] + script[end:]
    script = replace_once(
        script, "function contextLink(e){return activeDirections.has(directionOf(e))?"
        "link('Research tree','#tree'):link('Research archive','#archive')}",
        "function contextLink(e){return archiveTrail('decision/'+e.id)}",
    )
    script = replace_once(
        script, "(active?link('Research tree','#tree'):link('Research archive','#archive'))",
        "archiveTrail('decision/'+key)",
    )
    script = replace_once(
        script, "Current research in this direction", "Later work in this direction",
    )
    script = replace_once(
        script, "link('Search all cases','#cases')+link(familyName(e.f),archiveDirectionHref(e.f))",
        "archiveTrail('case/'+e.id)+link(familyName(e.f),archiveDirectionHref(e.f))",
    )
    # Keep all the archived routes, citations and source hypotheses. Render
    # one route at a time, using the same question selector as modern proofs.
    script = replace_once(script, "function proofPathsUI(){", "function proofPathsUI(id){")
    start = script.index(" const down=", script.index("function proofPathsUI(id)"))
    end = script.index("function programRecord(", start)
    script = (script[:start]
              + " historicalProofs(id,groups,[...routes,...priorDecemberRoutes,...earlierRoutes],node,cutoff);\n}\n"
              + script[end:])
    script = script.replace("Active continuations", "Later investigations")
    # Keep historical case bookmarks, including their original query parameters.
    # The case browser only needs its text search and clear button.
    script = replace_once(
        script,
        "Search '+meta.entries.length+' historical cases by keyword, research direction, or outcome.",
        "Search '+meta.entries.length+' historical cases by keyword.",
    )
    for label, control, collection, default in (
        ("Research direction", "case-family", "directions", "All directions"),
        ("Outcome", "kind", "Object.entries(names)", "All outcomes"),
    ):
        script = replace_once(
            script,
            f"""<label>{label}<select id="{control}"><option value="">{default}</option>'+options({collection})+'</select></label>""",
            f'<input type="hidden" id="{control}">',
        )
    before, rest = script.split("function programHeader(view){")
    tail = rest[rest.index("function sensorHome(){"):]
    extension = "\n".join(
        Path(__file__).with_name(name).read_text()
        for name in ("dashboard.js", "dashboard.archive.js", "dashboard.proofs.js")
    )
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    return (
        before
        + "const library="
        + payload
        + ";\n"
        + extension
        + "\n"
        + tail
    )


def render(root, target, *, repo=None, live=None):
    data = collect(root, live)
    data["catalogue"] = catalogue(root)
    data["earlier"] = earlier_work(root, data["runs"])
    for run in data["runs"]:
        brief = run["brief"]
        source = (root / brief).resolve()
        if not source.is_relative_to(root.resolve()):
            raise ValueError("brief outside the checkout")
        data["earlier"][brief] = source.read_text(encoding="utf-8")
    data["programMap"] = (root / "programs/README.md").is_file()
    data["highlights"] = highlights(
        root, data["earlier"],
        ticket_keys={t["key"] for run in data["runs"] for t in run["tickets"]},
    )
    for program in data["programs"]:
        paths = list(program["notes"].values()) + [
            row["evidence"] for row in program["claims"].values()
        ]
        for path in paths:
            source = root / path
            if not source.resolve().is_relative_to(root.resolve()):
                raise ValueError("proof path outside the checkout")
            data["earlier"][path] = source.read_text(encoding="utf-8")
    data["revision"] = repo.rstrip("/").rsplit("/", 1)[-1] if repo else "main"
    # Some handbacks and null results arrived after the last catalogue freeze.
    data["reports"] = []
    for path in sorted((root / "metrics").rglob("*.md")):
        with path.open(encoding="utf-8") as source:
            first = next((line.strip() for line in source if line.strip()), "")
        title = first.lstrip("# ").strip() if first.startswith("#") else path.stem
        data["reports"].append([str(path.relative_to(root)), title])
    data["prefix"] = (
        repo.rstrip("/") if repo else os.path.relpath(root, target.parent)
    ) + "/"
    data["local"] = repo is None
    # The historical artifact is large. Only modify its small navigation and JS
    # sections, leaving all packed evidence, pinned snapshots and notices intact.
    template = Path(__file__).resolve().parents[1] / "graph/research-tree.html"
    start, packed = template.read_bytes().split(
        b'<script type="text/plain" id="metapack">', 1
    )
    packed, script = packed.rsplit(b'<script>\n"use strict";', 1)
    data["history"] = dashboard_history.load_history(packed, data["catalogue"], data["reports"])
    header = replace_once(
        start.decode().replace(
            "The computational value of information · Research atlas", "Research atlas"
        ),
        '<a href="#tree">Research tree</a><a href="#sensor">Sensor example</a>',
        '<a href="#tree">Research graph</a><a href="#highlights">Research highlights</a>'
        '<a href="#proof-paths">Proof paths</a>',
    )
    header = replace_once(
        header, "/blob/main/CONTENTS.md", "/blob/main/catalogue/CONTENTS.md"
    )
    header = replace_once(
        header,
        "</style>\n<nav",
        """html{scroll-padding-top:calc(var(--atlas-nav-height,0px) + 12px)}
body>nav[aria-label="Atlas navigation"]{position:sticky;top:0;z-index:20}
@media(max-width:720px){
 body>nav[aria-label="Atlas navigation"]{padding:8px 12px;gap:5px 14px;font-size:14px}
}
.program-pick{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-weight:600}
.program-pick select{max-width:100%;font-weight:400}
.program-set{margin:24px 0 36px}
.review-warning{color:#89351b;font-weight:600}
.program-context{font-size:14px;color:#476462;margin-bottom:4px}
.program-context span{color:#799792;margin:0 6px}
.program-set>h2{font-size:23px;margin:0 0 4px}
.program-set .map-node,.work-item{overflow-wrap:anywhere}
#treehits .map-nodes{max-width:none;margin-bottom:18px}
#archive-index summary{cursor:pointer;font-weight:600;margin-top:12px}
@media(max-width:600px){.program-tools{align-items:flex-start}.program-pick{width:100%}}
</style>
<nav""",
    )
    header = replace_once(
        header, "</style>\n<nav",
        Path(__file__).with_name("dashboard.css").read_text() + "</style>\n<nav",
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    body = atlas_script(script.decode(), data)
    with target.open("wb") as out:
        out.write(header.encode())
        out.write(b'<script type="text/plain" id="metapack">')
        out.write(packed)
        out.write(b'<script>\n"use strict";')
        out.write(body.encode())
    return str(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--repo")
    options = parser.parse_args()
    print(render(Path.cwd(), options.target, repo=options.repo))
