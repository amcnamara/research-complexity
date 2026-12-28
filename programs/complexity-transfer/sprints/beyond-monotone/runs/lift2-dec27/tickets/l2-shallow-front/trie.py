"""Exhaust the marks on a small full tree. Also test pruning on one shared product."""
from itertools import product
from random import Random


def exhaustive():
    k = 4
    # Tree vertices have heap indices 1..31. Count all discarded branches in
    # the maximizing bound even when pruning elsewhere destroys their leaves.
    tests = 0
    for mask in range(1 << ((1 << k) - 1)):
        def visit(i, depth, remaining):
            if remaining == 0:
                return 1 << (k - depth), 0
            if depth == k:
                return 0, 0
            marked = mask >> (i - 1) & 1
            a, b = visit(2 * i, depth + 1, remaining - marked)
            c, d = visit(2 * i + 1, depth + 1, remaining - marked)
            if marked:
                # Separate maxima need not arise from the same pruning.
                return max(a, c), max(b, d) + int(max(a, c) > 0)
            return a + c, b + d

        for j in range(k + 1):
            leaves, cost = visit(1, 0, j)
            assert leaves <= 1 << (k - j)
            assert cost <= j << (k - j)
            tests += 1
    print("labelings times mark requirements", tests)


def shared():
    rng = Random(407)
    k, n = 5, 6
    rows = list(product(range(3), repeat=n))
    vanished = 0
    for _ in range(75):
        j = rng.randint(1, k)
        marked = {i for i in range(1, 1 << k) if rng.randrange(3) != 0}
        # Each marked test has one certifying polarity and signed terms.
        polarity = {i: rng.randrange(2) for i in marked}
        terms = {i: [{a: rng.randrange(3) for a in rng.sample(range(n), 2)}
                     for _ in range(4)] for i in marked}
        reached = {}
        for x in rows:
            i, path = 1, []
            while i < 1 << k:
                if i in marked:
                    t = next((t for t in terms[i]
                              if all(x[a] == b for a, b in t.items())), None)
                    bit = polarity[i] if t else 1 - polarity[i]
                else:
                    bit, t = rng.randrange(2), None
                path.append((i, t))
                i = i * 2 + bit
            reached[x] = (i, path)
        good = {x for x in rows if sum(i in marked for i, _ in reached[x][1]) >= j}
        bad = {reached[x][0] for x in rows if x not in good}
        fixed = {}
        current = set(rows)
        visited = []
        for level in range(k):
            for i in range(1 << level, 2 << level):
                if i not in marked:
                    continue
                witnesses = [x for x in sorted(current & good)
                             if reached[x][1][level][0] == i
                             and sum(v in marked for v, _ in reached[x][1][:level]) < j]
                if not witnesses:
                    continue
                visited.append((i, level))
                certificate = next((reached[x][1][level][1] for x in witnesses
                                    if reached[x][1][level][1]), None)
                if certificate:
                    fixed.update(certificate)
                    current = {x for x in current
                               if all(x[a] == b for a, b in certificate.items())}
                assert current
        vanished += sum(not any(reached[x][1][level][0] == i for x in current & good)
                        for i, level in visited)
        assert len(visited) <= j << (k - j)
        assert len(fixed) <= 2 * len(visited)
        assert len(current) == 3 ** (n - len(fixed))
        assert len({reached[x][0] for x in current & good}) <= 1 << (k - j)
        assert len({reached[x][0] for x in current}) <= len(bad) + (1 << (k - j))
    assert vanished
    print("visited marks that lost their entire normal branch", vanished)


if __name__ == "__main__":
    exhaustive()
    shared()
