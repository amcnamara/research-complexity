"""Bounded alternate readings of a research question, never inferred equivalences."""

import re

from knowledge.spelling import normalize

COLLECTIONS = {"papers", "reading", "fulltext", "doi"}
# These are search leads, including adjacent problems and stronger/weaker models.
# Keep them symmetric and visible to the caller.
VOCABULARY = (
    ("satisfiability", "sat", "constraint satisfaction"),
    ("witness isolation", "unique satisfiability"),
    ("affine subspace", "affine flat"),
    ("linear sketch", "parity decision tree"),
    ("perfect matching", "matching problem"),
    ("bipartite matching", "assignment problem"),
    ("limited negations", "negation limited", "inversion complexity"),
    ("polynomial calculus", "algebraic proof complexity"),
    ("multiplicative complexity", "and gates"),
    ("quantum communication", "entanglement assisted communication"),
    ("equality testing", "fingerprinting"),
    ("error free", "zero error"),
    ("harmonic mean", "parallel sum"),
    ("fractional cover", "fractional partition"),
    ("boundary expansion", "unique neighbor expansion"),
    ("derandomization", "pseudorandom generator"),
    ("polynomial identity testing", "hitting set"),
    ("circuit lower bound", "circuit complexity"),
    ("advice", "nonuniform"),
)
SPLIT = re.compile(
    r"[;:?\n]|(?:\b(?:using|via|given|assuming|from|under|without|subject to|"
    r"by means of|such that|in order to|implies|reduces? to|with|over)\b)",
    re.I,
)
FILLER = set(
    "prove find give determine show obtain establish whether construct using via".split()
)


def variants(question, terms, keywords):
    """Keep the supplied problem intact and search its parts independently."""
    plans = []
    seen = {frozenset(terms)}

    def add(kind, words):
        key = frozenset(words)
        if len(key) >= 2 and key not in seen:
            plans.append({"kind": kind, "query": " ".join(words)})
            seen.add(key)

    # Parse the original text before dropping stop words or truncating the main query.
    parts = [
        [w for w in keywords(piece) if w not in FILLER]
        for piece in SPLIT.split(question)
    ]
    if len(parts) > 1:
        for part in parts[:3] + parts[-1:]:
            add("subproblem", part)
    focus = [w for w in terms if w not in FILLER]
    add("focus", focus)
    text = " ".join(re.findall(r"[^\W_]+", question.casefold()))
    for group in VOCABULARY:
        for phrase in group:
            pattern = r"\b" + phrase + r"\b"
            if not re.search(pattern, text):
                continue
            for alternative in group:
                if alternative != phrase:
                    if len(parts) > 1:
                        for part in parts:
                            clause = " ".join(part)
                            if re.search(pattern, clause):
                                add(
                                    "related terminology",
                                    keywords(re.sub(pattern, alternative, clause)),
                                )
                    add(
                        "related terminology",
                        keywords(re.sub(pattern, alternative, text)),
                    )
            break

    # Dropping an endpoint can uncover a missing prerequisite or a weaker result.
    if len(terms) >= 3:
        for span in (1, 2):
            add("relaxed", terms[:-span])
            add("relaxed", terms[span:])
        if len(terms) > 6:
            add("subproblem", terms[:4])
            add("subproblem", terms[-4:])
        # A single rare qualifier anywhere can eliminate every exact result.
        for i in range(1, len(terms) - 1):
            add("relaxed", terms[:i] + terms[i + 1 :])
    return plans[:10]


def expand(ranks, plans, lookup, terms):
    """Use only the best alternate rank per document. Repetition is not evidence."""
    for plan in plans:
        words = plan["query"].split()
        for position, n in enumerate(lookup(words), 1):
            rank = ranks.setdefault(n, {})
            if "bm25" in rank or "phrase" in rank:
                continue
            weight = {
                "subproblem": 0.61,
                "focus": 0.72,
                "related terminology": 0.63,
                "relaxed": 0.59,
            }[plan["kind"]]
            retained = len(set(words) & set(terms)) / len(terms)
            score = weight * (0.65 + 0.35 * retained) / (22 + position)
            if score > rank.get("alternate", {}).get("score", 0):
                rank["alternate"] = dict(plan, position=position, score=score)


# These pairs flag conflicting wording in a snippet, never a theorem-level verdict.
SCOPE_PAIRS = (
    ("uniformity", r"\buniform\b", r"\bnon[ -]?uniform\b"),
    (
        "error",
        r"\b(?:exact|zero[ -]error|error[ -]free)\b",
        r"\b(?:approximate|bounded[ -]error)\b",
    ),
    ("distribution", r"\bworst[ -]case\b", r"\b(?:average[ -]case|on average)\b"),
    (
        "construction",
        r"\b(?:constructive|explicit)\b",
        r"\bnon[ -]?(?:constructive|explicit)\b",
    ),
    (
        "direction",
        r"\b(?:prescribed|specified) (?:direction|subspace)",
        r"\bexists? (?:an? )?(?:affine )?(?:direction|subspace)",
    ),
    (
        "field",
        r"\bcharacteristic (?:two|2)\b",
        r"\bcharacteristic (?:different from|other than|not|≠|\\neq?) *(?:2|two)\b",
    ),
    ("randomness", r"\bdeterministic\b", r"\brandomi[sz]ed\b"),
)
FLAGS = {"withdrawn", "disputed", "withdrawal mentioned"}


def scope(text):
    text = " ".join(normalize(text.replace("$","")).split())
    result = {}
    for name, left, right in SCOPE_PAIRS:
        matches = [m[0] for pattern in (left, right) if (m := re.search(pattern, text))]
        if matches:
            result[name] = matches
    return result


def rerank(hit, requested, terms):
    """Demote explicit contrasts and weak subquery matches. Missing evidence stays unknown."""
    warnings = []
    if hit["status"] in FLAGS:
        warnings.append(hit["status"])
        hit["score"] *= 0.4
    text = hit["title"] + " " + hit["body"]
    if requested:
        seen = scope(text)
        for name, left, right in SCOPE_PAIRS:
            if name not in requested or name not in seen:
                continue
            want, found = requested[name], seen[name]
            if len(want) != 1:
                continue
            opposite = right if re.fullmatch(left, want[0]) else left
            for item in found:
                if re.fullmatch(opposite, item):
                    warnings.append(
                        f"check {name}: requested {want[0]}, snippet mentions {item}"
                    )
                    if len(found) == 1:
                        hit["score"] *= 0.78
    if "alternate" in hit["rank"]:
        words = set(re.findall(r"[^\W_]+", normalize(text)))
        overlap = len(words.intersection(terms)) / len(terms)
        hit["score"] *= 0.72 + 0.28 * overlap
    if warnings:
        hit["scope_warnings"] = warnings


def group_publications(hits):
    """Collapse only identifier-linked hits. The highest ranked record represents the work."""
    aliases = {}
    for hit in hits:
        if hit["index"] != "papers":
            continue
        doi = hit["meta"].get("doi", "")
        if re.fullmatch(r"10\.\d{4,9}/\S+", doi):
            aliases[hit["id"]] = "doi:" + doi.lower()
    works = {}
    output = []
    for hit in hits:
        if hit["index"] not in COLLECTIONS:
            output.append(hit)
            continue
        paper = hit["meta"].get("paper", hit["id"])
        key = aliases.get(paper, paper)
        if key not in works:
            works[key] = hit
            output.append(hit)
            continue
        primary = works[key]
        primary.setdefault("related_hits", []).append(
            {k: hit[k] for k in ("id", "title", "index", "status", "locator", "rank")}
        )
        for warning in hit.get("scope_warnings", []):
            if warning not in primary.setdefault("scope_warnings", []):
                primary["scope_warnings"].append(warning)
    return output
