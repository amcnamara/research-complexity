"""Check the two-port fibers and some fixed cubic faces. Standard library only."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

BITS = (0, 1)
ROWS = range(4)
EDGES = tuple(combinations(ROWS, 2))
# (row, own bit) in port order. The other exit is still available.
PORTS = ((3, 1), (0, 2))
FLAGS = {(j, i) for i in BITS for j in PORTS[i]}


def enumerate_covers(compiled, rows=tuple(ROWS), used=()):
    """Each named edge holds its real rows and can consume a shared dummy."""
    if not rows:
        yield ()
        return
    j, *rest = rows
    for k in rest:
        for tail in enumerate_covers(compiled, tuple(t for t in rest if t != k), used):
            yield (("pair", j, k),) + tail
            if compiled:
                for i in BITS:
                    if {j, k} == set(PORTS[i]):
                        yield (("joint", i),) + tail
    for i in BITS:
        for tail in enumerate_covers(compiled, tuple(rest), used):
            yield (("exit", j, i),) + tail
        if compiled and (j, i) in FLAGS and i not in used:
            for tail in enumerate_covers(compiled, tuple(rest), used + (i,)):
                yield (("shared", j, i),) + tail


def decode(cover):
    original = []
    for kind, i, *other in cover:
        if kind == "joint":
            original.extend(("exit", j, i) for j in PORTS[i])
        elif kind == "shared":
            original.append(("exit", i, *other))
        else:
            original.append((kind, i, *other))
    return frozenset(original)


def canonical(original):
    selected = set(original)
    dummies = set(range(4)) | {4, 5}
    for i in BITS:
        flags = {("exit", j, i) for j in PORTS[i]} & selected
        selected -= flags
        if len(flags) == 2:
            selected.add(("joint", i))
        elif flags:
            selected.add(("shared", *next(iter(flags))[1:]))
            dummies.remove(4 + i)
    for kind, j, *_ in selected:
        if kind == "exit":
            dummies.remove(j)
    assert decode(selected) == original
    # Verify the twin completion literally, counting each endpoint once.
    counts = Counter()
    for layer in BITS:
        for kind, j, *other in selected:
            if kind == "joint":
                endpoints = PORTS[j]
            elif kind == "pair":
                endpoints = (j, other[0])
            else:
                endpoints = j, 4 + j if kind == "exit" else 8 + other[0]
            counts.update((layer, v) for v in endpoints)
        counts.update((layer, 4 + d) for d in dummies)
    assert counts == Counter(product(BITS, range(10)))
    return frozenset(selected)


def two():
    original = {frozenset(c) for c in enumerate_covers(False)}
    fibers = defaultdict(set)
    for cover in enumerate_covers(True):
        fibers[decode(cover)].add(frozenset(cover))
    assert original == set(fibers) and len(original) == 43
    lifts = {c: canonical(c) for c in original}
    assert all(lifts[c] in fibers[c] for c in original)
    rng = Random(4329)
    signs = set()
    for case in range(300):
        def weight():
            if case == 0:
                return 0
            return rng.randrange(-7, 8) * (2**80 if case == 2 else 1)

        raw = set().union(*original)
        # Sort keys so the hash seed cannot change the weighting.
        raw = {edge: weight() for edge in sorted(raw)}
        hinge = [(weight(), weight(), weight()) for _ in BITS]
        if case == 1:
            hinge = [(0, 1, -1), (-1, 1, 1)]
            raw = {e: 10 if e[0] == "exit" and e[1:] in FLAGS else -100 for e in raw}
        weights = dict(raw)
        base = 0
        for i, (c, a, b) in enumerate(hinge):
            h, f, g, t = [max(0, w) for w in (c, c+a, c+b, c+a+b)]
            base += h
            delta = t - f - g + h
            signs.add((delta > 0) - (delta < 0))
            total = delta
            for row, value in zip(PORTS[i], (f, g)):
                adj = raw["exit", row, i] + value - h
                weights["shared", row, i] = adj
                weights["exit", row, i] = adj + min(0, delta)
                total += adj
            weights["joint", i] = total
        for original_cover in original:
            selected = sum(raw[e] for e in original_cover)
            coeff = [c + a*(("exit", u, i) in original_cover)
                       + b*(("exit", v, i) in original_cover)
                     for i, ((c, a, b), (u, v)) in enumerate(zip(hinge, PORTS))]
            values = {x: selected + sum(s*b for s, b in zip(coeff, x))
                      for x in product(BITS, repeat=2)}
            exact = max(values.values())
            assert {x for x, score in values.items() if score == exact} == {
                x for x in values if all(s == 0 or b == (s > 0) for s, b in zip(coeff, x))}
            compiled = {c: base + sum(weights[e] for e in c) for c in fibers[original_cover]}
            assert max(compiled.values()) == compiled[lifts[original_cover]] == exact
    assert signs == {-1, 0, 1}
    print("Two ports: 300 scores x 43 fibers, 4 bit choices each,",
          sum(map(len, fibers.values())), "compiled covers per score")


def cubic():
    # Small fixed graphs only. Count face generators over every bit vector.
    k4 = tuple(combinations(range(4), 2))
    k33 = tuple(product(range(3), range(3, 6)))
    for edges in (k4, k33 + tuple((i+6, j+6) for i, j in k33)):
        m = 2 * len(edges) // 3
        assert m % 4 == 0
        labels = list(range(9*m//2))
        Random(m).shuffle(labels)
        port = {i: labels[3*i:3*i+3] for i in range(m)}
        centers = labels[3*m:]
        pairs = [(port[i].pop(), port[j].pop()) for i, j in edges]
        assert not any(port.values())
        assert set(centers).isdisjoint(set(sum(pairs, ())))
        counts = Counter()
        for orient in product(BITS, repeat=len(edges)):
            # A center consumes one row. The opposite port exits to its own bit.
            consumed = {p[t] for p, t in zip(pairs, orient)}
            assert len(consumed) == len(centers)
            forbidden = {e[t] for e, t in zip(edges, orient)}
            allowed = sorted(set(range(m)) - forbidden)
            for mask in product(BITS, repeat=len(allowed)):
                counts[sum(bit << i for bit, i in zip(mask, allowed))] += 1
        for code in range(2**m):
            x = [(code >> i) & 1 for i in range(m)]
            count = 0 if any(x[i]*x[j] for i, j in edges) else 2**sum(
                not (x[i] or x[j]) for i, j in edges)
            assert counts[code] == count
        assert counts[0] == 2**len(edges)
        print("Cubic face:", m, "labels,", len(counts), "nonempty fibers,",
              sum(counts.values()), "completions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    two()
    cubic()
