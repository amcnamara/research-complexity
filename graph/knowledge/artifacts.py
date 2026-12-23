"""Index pinned public research files as text. Never import or execute their contents."""

import hashlib
import json
import re
from urllib.parse import quote

from knowledge.sources import download
from knowledge.store import HERE, SOURCES, building, digest

PINS = HERE / "artifacts.jsonl"
MAX_BYTES = 1_500_000


def sources():
    for line in PINS.read_text(encoding="utf-8").splitlines():
        project = json.loads(line)
        repo, rev = project["repo"], project["rev"]
        if not re.fullmatch(r"[\w-]+/[\w.-]+", repo) or not re.fullmatch("[a-f0-9]{40}", rev):
            raise ValueError(f"Expected GitHub repo and immutable revision for {repo}")
        for path, sha in project["files"].items():
            if any(s in ("", ".", "..") for s in path.split("/")) or not re.fullmatch("[a-f0-9]{64}", sha):
                raise ValueError(f"Invalid file pin for {repo}/{path}")
            url = f"https://raw.githubusercontent.com/{repo}/{rev}/" + quote(path)
            cache = SOURCES / "artifacts" / hashlib.sha256(url.encode()).hexdigest()
            yield project, path, sha, url, cache


def fetch():
    for _, _, sha, url, cache in sources():
        download(url, cache, sha, max_bytes=MAX_BYTES)


def build():
    with building("artifacts") as g:
        g.info.update(pins=digest(PINS), files=0)
        for project, path, sha, _, cache in sources():
            repo, rev = project["repo"], project["rev"]
            if not cache.is_file() or cache.stat().st_size > MAX_BYTES or digest(cache) != sha:
                raise ValueError(f"Missing or changed {repo}/{path}. Check pins and fetch artifacts.")
            lines = cache.read_text(encoding="utf-8").splitlines()
            if not lines or any("\0" in line for line in lines):
                raise ValueError(f"Expected a nonempty text artifact for {repo}/{path}")
            g.info["files"] += 1
            for i in range(0, len(lines), 60):
                part = lines[i:i + 60]
                anchor = f"#L{i+1}-L{i+len(part)}"
                url = f"https://github.com/{repo}/blob/{rev}/{quote(path)}{anchor}"
                uid = g.node(
                    f"artifact:{repo}@{rev}:{path}:{i+1}", "passage",
                    f"{project['title']} · {repo}/{path}{anchor}", "\n".join(part),
                    locator=url, status="source text", tags=project["topics"],
                    revision=rev, sha256=sha, path=path,
                )
                if i == 0:
                    for target in project.get("related", []):
                        g.link(uid, "related", target, url, grade="registered",
                               detail="Curated research connection, no verification implied")
