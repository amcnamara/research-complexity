"""Small exhaustive checks of the two counting arguments in ports.md."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product


def even(edges):
    return all(v % 2 == 0 for v in Counter(i for e in edges for i in e).values())


def multigraphs():
    classes = list(combinations_with_replacement(range(3), 2))
    tested = unions = 0
    for counts in product(range(3), repeat=len(classes)):
        edges = [e for e, c in zip(classes, counts) for _ in range(c)]
        simple = set(e for e in edges if e[0] != e[1])
        if 2 * len(simple) >= len(edges):
            continue
        tested += 1
        indices = defaultdict(list)
        for j, e in enumerate(edges):
            indices[e].append(j)
        cycles = []
        for (u, v), js in indices.items():
            if u == v:
                cycles.extend(frozenset([j]) for j in js)
            elif len(js) == 2:
                cycles.append(frozenset(js))
        assert 2 * len(cycles) >= len(edges) - len(simple)
        sets = set()
        for mask in product((0, 1), repeat=len(cycles)):
            chosen = frozenset().union(*(c for bit, c in zip(mask, cycles) if bit))
            assert chosen not in sets and even(edges[j] for j in chosen)
            sets.add(chosen)
        unions += len(sets)
    print(f"parallel or loop cases {tested}, distinct cycle unions per instance summed {unions}")


def simple_paths():
    # Check every endpoint, including the best endpoint required in the proof.
    edges = list(combinations(range(5), 2))
    groups = checks = 0
    for bits in product((0, 1), repeat=len(edges)):
        nbr = [set() for _ in range(5)]
        for flag, (u, v) in zip(bits, edges):
            if flag:
                nbr[u].add(v)
                nbr[v].add(u)
        for root in range(5):
            paths = [(root,)]
            for length in range(1, 5):
                paths = [p + (v,) for p in paths for v in nbr[p[-1]] if v not in p]
                d = min(map(len, nbr))
                assert len(paths) >= max(d - length, 0)**length
                buckets = defaultdict(list)
                for p in paths:
                    s = frozenset(tuple(sorted(e)) for e in zip(p, p[1:]))
                    buckets[p[-1]].append(s)
                for bucket in buckets.values():
                    groups += 1
                    s0 = bucket[0]
                    diffs = {s0 ^ s for s in bucket}
                    assert len(diffs) == len(bucket)
                    for diff in diffs:
                        assert len(diff) <= 2*length and even(diff)
                        checks += 1
    print(f"endpoint groups {groups}, distinct differences per group summed {checks}")


def raw_ports():
    # Test both global insertions with an arbitrary downstream Boolean function
    # of the resulting signal, the other selector and a free context bit.
    tests = 0
    for downstream in product(range(2), repeat=8):
        def f(r, s, x):
            return downstream[4*r + 2*s + x]

        for r, x in product(range(2), repeat=2):
            assert f(0 & r, 1, x) == f(1 & 0, 1, x)
            assert f(1 | r, 0, x) == f(0 | 1, 0, x)
            tests += 2
    print(f"whole-input row identities {tests}")

    # Bypasses violate (2) even when each selector has one correctly
    # oriented reader. No optimality is claimed for this control.
    def partial(a, b, r, s, z):
        return r ^ (a & r) ^ s ^ (b | s) ^ z

    rows = {(a, b): tuple(partial(a, b, *x) for x in product(range(2), repeat=3))
            for a, b in product(range(2), repeat=2)}
    assert len(set(rows.values())) == 4
    failures = 0
    for e, mapping in product(range(2), product(range(5), repeat=3)):
        def substitute(x):
            return tuple((x + (0, 1))[i] for i in mapping)

        read = tuple(partial(e, e, *substitute(x)) for x in product(range(2), repeat=3))
        assert rows[0, 1] != read
        failures += 1
    print(f"failed extreme-row substitutions with bypasses {failures}")


if __name__ == "__main__":
    multigraphs()
    simple_paths()
    raw_ports()
