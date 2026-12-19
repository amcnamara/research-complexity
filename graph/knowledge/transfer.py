"""Rank for a receiving statement without interpreting lexical agreement as implication."""

from collections import defaultdict
from contextlib import closing
import json

from knowledge import spelling
from knowledge.store import DIMENSIONS, open_readonly, snapshot

FIELDS = (*DIMENSIONS, "distribution", "output", "role")
# Operation queries supplement the statement. They are discovery prompts, never proof edges.
PROBES = {
    "claim:SIZE": "nonuniform Boolean circuit lower bound unrestricted sharing size SAT",
    "claim:CLOCK": "single verifier diagonalization clocked polynomial decider",
    "claim:MISS": "deterministic forced history public bit error",
    "claim:FIND": "safe pair exclusion preserving a live witness",
    "claim:BIAS": "public signed reader forced histories correlation polynomial conditional cost",
    "claim:QBIAS": "coherent signed reader inverse preparation forced histories",
    "claim:REMOVE": "derandomize randomized verified SAT search",
    "result:GAP": "genuine pair corrected separating parity sufficient constant signed clauses",
    "result:SCORE": "signed residual genuine matched substitute address public orientation",
}
DEPENDENCIES = ("requires", "needs_input")
SIGNALS = (
    *DEPENDENCIES,
    "compares",
    "addresses",
    "verified_by",
    "contradicted_by",
    "refutes",
    "blocked_by",
    "discharges",
)


def resolve(uid):
    if ":" in uid or "/" in uid:
        return uid
    if "=" in uid:
        return "goal:" + uid
    return "claim:" + uid


def prepare(uid):
    from knowledge.query import record, neighbors
    from knowledge.annotations import fingerprint

    target = record(resolve(uid))
    if not target:
        raise ValueError("unknown receiving obligation " + uid)
    target_id = target["id"]
    edges = defaultdict(list)
    reviews = {}
    for e in neighbors(target_id, relations=SIGNALS, limit=500):
        other = e["src"] if e["direction"] == "in" else e["dst"]
        if other.startswith(("review:", "route:")):
            continue
        edges[other].append(e)
    with closing(open_readonly(snapshot("local"))) as db:
        for row in db.execute(
            """SELECT n.id,n.meta FROM edges e JOIN nodes n ON n.id=e.src
                  WHERE e.dst=? AND e.rel='addresses' AND n.kind='review'""",
            (target_id,),
        ):
            item = json.loads(row["meta"])
            src = item["source"]
            stale = any(fingerprint(db, item[k]) != item[k + "_digest"] for k in ("source", "receiver"))
            reviews[src] = dict(item, id=row["id"], stale=stale)
    return dict(target=target, edges=dict(edges), reviews=reviews)


def values(scope, key):
    raw = scope.get(key, [])
    return {spelling.normalize(v) for v in ([raw] if isinstance(raw, str) else raw)} - {
        "not-specified",
        "unknown",
        "",
    }


def assess(row, context):
    """Keep comparisons directional. A conditional theorem can be a good receiver match."""
    target = context["target"]
    need = target["meta"].get("scope", {})
    have = row["meta"].get("scope", {})
    edges = context["edges"].get(row["id"], [])
    review = context["reviews"].get(row["id"])
    issues = []
    checks = {}
    for k in FIELDS:
        a, b = values(need, k), values(have, k)
        if a:
            checks[k] = "unknown" if not b else "same labels" if a == b else "compare"

    def warn(field, message):
        issues.append(dict(field=field, reason=message))

    if values(need, "uniformity") == {"uniform"} and "nonuniform" in values(have, "uniformity"):
        warn("uniformity", "Nonuniform advice needs a uniform construction.")
    models = values(have, "model")
    wanted = values(need, "model")
    if (
        "quantum" in models
        and "quantum" not in wanted
        and wanted & {"classical", "deterministic", "randomized"}
    ):
        warn("model", "Quantum resources require a classical simulation here.")
    if "coherent" in wanted and models and "coherent" not in models:
        warn("model", "Check coherent implementation and inverse access.")
    if "deterministic" in wanted and "randomized" in models and "deterministic" not in models:
        warn("model", "A randomized procedure still needs derandomization.")
    inputs = values(have, "access")
    allowed = values(need, "access")
    if allowed:
        for item, msg in (
            ("supplied-layout", "Recover the layout from the permitted input."),
            ("formal-readings", "A comparison over formal readings need not apply to the actual pair."),
            ("witness", "The receiving procedure lacks a witness."),
            ("oracle", "The receiving statement does not supply this oracle."),
            ("external-premise", "Keep the external premise explicit."),
        ):
            if item in inputs - allowed:
                warn("access", msg)
    # Only a documented relation can supply a specific mismatch about constants or populations.
    for e in edges:
        if e["rel"] in DEPENDENCIES and e["direction"] == "in":
            warn("role", "This result uses the requested operation as a premise.")
        if e["rel"] in ("compares", "contradicted_by", "refutes", "blocked_by") and e["detail"]:
            warn(e["rel"], e["detail"])
    if (
        need.get("role") == "produces"
        and have.get("role") == "consumes"
        and not any(x["field"] == "role" for x in issues)
    ):
        warn("role", "Check the operation assumed by this consumer.")
    if have.get("role") == "obstruction":
        warn("role", "An obstruction tests a proposed argument. Check its restricted domain.")
    if row["status"] in ("withdrawn", "refuted", "disputed", "open", "external"):
        warn("status", "Recorded status is " + row["status"] + ".")
    if need and have:
        for k in ("quantifiers", "resources", "distribution", "output"):
            if checks.get(k) == "compare":
                warn(k, "Required " + str(need[k]) + ". Offered " + str(have[k]) + ".")
    state = "inspect" if have else "unassessed"
    factor = 1.0
    if row["kind"] in {"ticket", "route"}:
        factor = 0.35
    if issues:
        state = "check scope"
        factor = (
            0.40
            if any(i["field"] in ("uniformity", "model", "access", "role", "status") for i in issues)
            else 0.95
        )
    if not issues and have and need and checks.get("output") == "same labels":
        factor = 1.12
    bonus = 0
    if row["kind"] == "decision" and any(e["rel"] == "addresses" for e in edges):
        bonus = 0.023
    if review:
        if review["stale"]:
            state = "stale review"
            warn("review", "The evidence or receiving statement changed. Renew the review.")
            factor = 0.5
        else:
            state = review["verdict"]
            if state in ("direct", "conditional"):
                bonus = 0.14 if state == "direct" else 0.10
            else:
                factor = 0.35
            warn("limit", review["limit"])
    advisory = state in {"mismatch", "counterexample", "stale review"} or (
        state == "check scope"
        and any(
            i["field"]
            in {
                "role",
                "access",
                "uniformity",
                "model",
                "status",
                "compares",
                "contradicted_by",
                "refutes",
                "blocked_by",
            }
            for i in issues
        )
    )
    return dict(
        advisory=advisory,
        receiver=target["id"],
        state=state,
        checks=checks,
        issues=issues,
        review=review,
        relations=edges,
        multiplier=factor,
        bonus=bonus,
    )


def trace(start, *, limit=3, semantic=False, sources=None):
    """Share duplicate subgoals. Keep alternatives distinct from joint premises."""
    from knowledge.query import record, neighbors, search

    nodes = {}

    def visit(uid, chain):
        if uid in chain:
            raise ValueError("cyclic proof dependency: " + " -> ".join((*chain, uid)))
        if uid in nodes:
            return
        node = record(uid)
        if not node:
            raise ValueError("unknown trace target " + uid)
        alternatives = node["kind"] == "goal"
        edges = list(
            neighbors(
                uid,
                "in" if alternatives else "out",
                ("alternative_for",) if alternatives else DEPENDENCIES,
                limit=500,
            )
        )
        children = [e["src"] if alternatives else e["dst"] for e in edges]
        data = dict(
            status=node["status"],
            statement=node["body"],
            source=node["locator"],
            lean=node["meta"].get("lean", "ungraded"),
            dependencies=edges,
        )
        data["any_of" if alternatives else "all_of"] = children
        nodes[uid] = data
        for child in children:
            visit(child, (*chain, uid))
        if node["kind"] in ("claim", "result") and node["status"] == "open":
            data["operation"] = PROBES.get(uid, node["body"])
            res = search(
                data["operation"],
                receiver=uid,
                sources=sources,
                semantic=semantic,
                role="supervisor",
                limit=limit,
                separate=True,
            )
            data["cautions"] = res["cautions"]
            data["candidates"] = [
                dict(id=h["id"], title=h["title"], source=h["locator"], assessment=h["assessment"])
                for h in res["hits"]
            ]

    uid = resolve(start)
    visit(uid, ())
    return dict(
        root=uid,
        nodes=nodes,
        open_operations=[k for k, v in nodes.items() if "operation" in v],
        external=[k for k, v in nodes.items() if v["status"] == "external"],
    )
