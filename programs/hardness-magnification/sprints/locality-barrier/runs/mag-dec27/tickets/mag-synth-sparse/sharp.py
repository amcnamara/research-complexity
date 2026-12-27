"""Finite controls for the supervisor's two bounds in sharp.md."""

from collections import Counter, deque
from itertools import combinations, permutations, product


def extract(vertices, edges):
    # Edges keep their individual numbers, also across parallel copies.
    active = set(vertices)
    live = set(range(len(edges)))
    while active:
        degrees = Counter(v for e in live for v in edges[e])
        small = {v for v in active if degrees[v] <= 3}
        if not small:
            break
        old = len(live)
        active -= small
        live = {e for e in live if set(edges[e]) <= active}
        assert old - len(live) <= 3 * len(small)
    if len(edges) > 3 * len(vertices):
        assert active
    n = (len(vertices) - 1).bit_length()
    for root in active:
        path, queue = {root: ()}, deque([root])
        while queue:
            v = queue.popleft()
            for e in sorted(live):
                if v in edges[e]:
                    w, = set(edges[e]) - {v}
                    if w not in path:
                        path[w] = path[v] + (e,)
                        queue.append(w)
        for radius in range(1, n + 2):
            ball = {v for v in path if len(path[v]) <= radius}
            inside = {e for e in live if set(edges[e]) <= ball}
            if len(inside) <= len(ball):
                assert len(ball) >= 2 ** radius
                continue
            tree = {e for v in ball for e in path[v]}
            extra = sorted(inside - tree)[:2]
            selected = set(extra)
            for e in extra:
                for v in edges[e]:
                    selected.update(path[v])
            used = {v for e in selected for v in edges[e]}
            assert len(used) + 1 == len(selected) <= 4 * n + 6
            break
        else:
            raise AssertionError("no excess")
    return len(active)


def graphs():
    tested = roots = 0
    for size in range(2, 5):
        pairs = list(combinations(range(size), 2))
        for mult in product(range(4), repeat=len(pairs)):
            edges = [e for count, e in zip(mult, pairs) for _ in range(count)]
            roots += extract(range(size), edges)
            tested += 1
    # The first two extra edges can be parallel, including at the dummy.
    assert extract(range(3), [(0, 1)] * 10 + [(0, 2)]) == 2
    print("multigraphs", tested, "core roots", roots, "plus dummy control")


def attainable():
    # All two-row linear parts on five bits and all output translations.
    n = 5
    chunks = (3, 12, 16)
    words = range(1 << n)
    matrices = trials = exceptions = 0
    for a, b in product(words, repeat=2):
        labels = [((x & a).bit_count() % 2) + 2 * ((x & b).bit_count() % 2)
                  for x in words]
        width = len(set(labels))
        bad = [c for c in chunks if {labels[x] for x in words if x & c == 0}
               != set(labels)]
        assert 2 ** len(bad) <= width
        exceptions += len(bad)
        for offset in range(4):
            z = [v ^ offset for v in labels]
            for c in chunks:
                if c not in bad:
                    # The actual pairs realize the entire Cartesian product.
                    observed = {(z[x], x & c) for x in words}
                    assert len(observed) == width * (1 << c.bit_count())
            for raw in words:
                fiber = sum(z[x] == z[0] and (x & raw) == 0 for x in words)
                assert fiber * width * (1 << raw.bit_count()) >= len(words)
                trials += 1
            matrices += 1
    print("affine maps", matrices, "zero fibers", trials,
          "exceptional chunks before translation", exceptions)


def paths():
    # Zero and four units get distinct labels. Permit ignored label bits.
    chunks = (1, 2, 12)
    count = ignored = 0
    for values in permutations(range(1, 8), 4):
        ids = dict(zip((0, 1, 2, 4, 8), (0, *values)))
        choices = []
        for chunk in chunks:
            choices.append([mask for mask in range(8) if all(
                ((ids[x] ^ ids[y]) & mask) or (x & chunk) == (y & chunk)
                for x, y in combinations(ids, 2))])
        for reads in product(*choices):
            load = Counter()
            for c, r in zip(chunks, reads):
                for x in ids:
                    if x & c:
                        delta = (ids[x] ^ ids[0]) & r
                        assert delta
                        load[delta & -delta] += 1
            bit, a = load.most_common(1)[0]
            assert 3 * a >= 4
            assert a <= sum(bool(v & bit) for v in values)
            assert a <= 2 * sum(bool(r & bit) for r in reads)
            ignored += any(r != 7 for r in reads)
            count += 1
    assert ignored
    print("literal assignments", count, "omitting some bits", ignored)


if __name__ == "__main__":
    graphs()
    attainable()
    paths()
