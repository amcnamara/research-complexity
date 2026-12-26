"""Three graphs on the same finite binary input, including every illegal gate."""

from collections import Counter, defaultdict
from pathlib import Path
from random import Random
import sys

from counts import Counts, ONE, ZERO

# Reuse the graph audit from the pinned acyclic parent, with the new
# injection built below. The pyramid and collector convention is unchanged.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-lift-acyclic"))
from instance import audit, descent, pyramid  # noqa: E402


def pair(n, k, rng, force):
    """Build actual binary addresses and tables, optionally prescribing the word."""
    ans = []
    for i in range(n):
        a = rng.randrange(1 << k)
        x, y = rng.randrange(1 << k), rng.randrange(1 << k)
        if force is not None:
            flip = (((x & ~a) | (y & a)).bit_count() % 2) ^ force[i]
            x ^= flip & ~a
            y ^= flip & a
        ans.append(((x & ~a) | (y & a)).bit_count() % 2)
    assert force is None or ans == force
    return ans


def graph(s, bits, valid, mode):
    undirected = mode == "parity"
    injection = mode == "injection"
    terminals = defaultdict(list)
    incoming = defaultdict(list)
    outgoing = defaultdict(list)
    arcs = []
    tags = []
    for name, (i, side, gate) in enumerate(s.gates):
        if (i == s.m) != injection or (undirected and i != 0):
            continue
        for _ in range(1 if injection else 2**i):
            start = len(tags)
            tags.extend([name] * 6)
            ins, outs = [], []
            for port, var in enumerate(gate):
                if var == ZERO or not bits[var]:
                    continue
                v = start + port
                if undirected:
                    terminals[var].append(v)
                    (ins if len(ins) == len(outs) else outs).append(v)
                elif (port == 2) != bool(side):
                    incoming[var].append(v)
                    ins.append(v)
                else:
                    outgoing[var].append(v)
                    outs.append(v)
            if not ins and not outs:
                arcs.extend((start + j, start + (j + 1) % 6) for j in range(6))
                continue
            diff = abs(len(ins) - len(outs))
            if diff:
                assert diff <= 2 and valid[name]
                min(ins, outs, key=len).extend(range(start + 3, start + 3 + diff))
            unused = sorted(set(range(start, start + 6)) - set(ins + outs))
            path = [ins[0], *unused, outs[0]]
            arcs.extend(zip(path, path[1:]))
            arcs.extend(zip(ins[1:], outs[1:], strict=True))
    if injection:
        for bit in s.columns:
            bridge = len(tags)
            tags.append(None)
            if bits[bit]:
                incoming[bit].append(bridge)
            outgoing[ONE].append(bridge)
        assert len(tags) == 12 * s.n * (s.n + 1) + s.n
    root = len(tags)
    tags.append(None)
    if undirected:
        terminals[ONE].append(root)
        for vs in terminals.values():
            arcs.extend(zip(vs[::2], vs[1::2], strict=True))
    else:
        # Add the root at the start, so it supplies row zero in the injection.
        outgoing[ONE].insert(0, root)
        assert incoming.keys() == outgoing.keys()
        for bit in incoming:
            arcs.extend(zip(outgoing[bit], incoming[bit], strict=True))
    if not injection:
        for label, good in enumerate(valid):
            j = len(tags)
            tags.extend([label] * 3)
            arcs.extend([(j, j + 1), (j + 1, j + 2)])
            if not good:
                arcs.append((j + 2, j))

    if undirected:
        adj = [set() for _ in tags]
        for a, b in arcs:
            assert a != b and b not in adj[a]
            adj[a].add(b)
            adj[b].add(a)
        assert len(adj[root]) == 1
        assert all(1 <= len(ns) <= 2 for ns in adj)
        reports = {tags[j] for j, ns in enumerate(adj) if j != root and len(ns) != 2}
    else:
        nxt = dict(arcs)
        prev = {b: a for a, b in arcs}
        assert len(arcs) == len(nxt) == len(prev)
        assert root not in prev and root in nxt
        actual = {
            (i, nxt.get(i, i))
            for i in range(len(tags))
            if prev.get(nxt.get(i, i), nxt.get(i, i)) == i
        }
        assert actual == set(arcs)
        assert all(i in prev or i in nxt for i in range(len(tags)))
        if injection:
            assert all(i in nxt or valid[tag] for i, tag in enumerate(tags))
            return root, nxt, prev, tags
        reports = {
            tags[i]
            for i in range(len(tags))
            if i != root and (i not in nxt or i not in prev)
        }
    assert reports == {i for i, b in enumerate(valid) if b}
    return len(tags)


def check(n, m):
    rng = Random(2000 * n + m)
    s = Counts(n, m)
    dag = pyramid(n)
    size = len(s.forms) + len(dag)
    seen = set()
    patterns = Counter()
    example = None
    for trial in range(66):
        physical = pair(size, 4, rng, [trial] * size if trial < 2 else None)
        bits = physical[: len(s.forms)] + [0, 1]
        valid = []
        weight = 0
        for i, side, (u, e, v) in s.gates:
            err = bits[v] - bits[u] - bits[e]
            patterns[(side, bits[u], bits[e], bits[v])] += 1
            valid.append(err != 0)
            if i < m:
                weight += (-1) ** side * 2**i * err
        assert weight == 1
        blocks = descent(n, dag, physical[len(s.forms) :], valid)
        seen.update(i for i, good in enumerate(valid) if good)
        d = graph(s, bits, valid, "directed")
        a = graph(s, bits, valid, "parity")
        inj = graph(s, bits, valid, "injection")
        if m == 2 and trial == 2:
            example = audit(1, *inj, valid, blocks)
    assert len(patterns) == 16
    assert len(seen) == len(valid)
    return size, len(valid), a, d, example


if __name__ == "__main__":
    for p, h in [(2, 2), (3, 3), (4, 4)]:
        print(
            "N, m, bits, labels, parity/directed sizes, full row audit",
            p,
            h,
            check(p, h),
        )
