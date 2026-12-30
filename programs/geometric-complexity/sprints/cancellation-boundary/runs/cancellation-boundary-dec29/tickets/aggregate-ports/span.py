"""Finite checks for constant prices, prescribed ties and aligned spans."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random
from paired import assignments, chart, coefficients, external_cases, layout, out, pair


def packed(n, m, ext):
    groups, links, _ = layout(n, m, ext, True)
    slots = {}
    for i, g in enumerate(groups):
        # The extra slots at the first and last copy are the two outside ends.
        packets = [(3*g[0], 3*g[0]+1)]
        packets.extend((3*g[j], 3*g[j+1]) for j in range(1, len(g)-1, 2))
        packets.append((3*g[-1], 3*g[-1]+2))
        assert len(packets) == n
        for j, p in zip((t for t in range(n+1) if t != i), packets, strict=True):
            slots[i, j] = p
    data = {}
    for (i, j), rows in ext.items():
        (a, p), (b, t) = slots[i, j], slots[j, i]
        assert a % 3 == 0
        data[i, j] = a, b, p, t, rows
    return groups, links, data


def price(m, plan, mask, width):
    groups, links, ports = plan
    live = {b for g in groups for b in g}
    allowed = set()
    seen = set()
    free = set()
    def connect(a, b):
        allowed.add(pair(a, b))
        seen.update((a, b))
        allowed.update((out(a, a//3), out(b, b//3)))
    for a, b in links:
        connect(a, b)
    for reader, source, p, t, rows in ports.values():
        connect(reader, source)
        free.add(reader)
        ((a, i), (b, j)) = rows
        allowed.update((pair(a, b), pair(p, a), pair(t, b),
                        out(p, p//3), out(t, t//3), out(a, i), out(b, j)))
        seen.update((a, b, p, t))
    allowed.update(out(r, 0) for r in range(9*m//2) if r not in seen)
    score = Counter({k: 2 if k[0] == 'edge' else 1 for k in allowed})
    for b in range(m):
        if b not in live:
            score['x', b] -= 2*(3-width)+1
        else:
            for j in range(3):
                r = 3*b+j
                if r in free:
                    continue
                score['x', b] -= 1
                score[out(r, b)] -= 1
                if j < width:
                    score['z', r] += 2
    score['x', groups[0][0]] += 1
    score['aggregate'] += 2
    secondary = Counter()
    for e, (read, _, _, _, ((a, i), (b, j))) in ports.items():
        if e in mask:
            secondary[pair(a, b)] += 1
            secondary['z', read] -= 1
        else:
            secondary[pair(a, b)] -= 1
    total = Counter({k: 2*c for k, c in score.items()})
    total.update(secondary)
    assert total['aggregate'] == 4 and max(map(abs, total.values())) <= 10
    return total, score, secondary


def dot(p, u):
    return sum(v*u[k] for k, v in p.items())


def checks():
    tested = 0
    for n in (3, 4, 6):
        m = 4*((2*(n+1)*(n-1)+2*n*(n+1)+3)//4)
        for ext in external_cases(n, m):
            plan = packed(n, m, ext)
            for width in (1, 2):
                words = list(product((0, 1), repeat=len(ext))) if n == 3 else [
                    [0]*len(ext), [1]*len(ext), [i % 2 for i in range(len(ext))]]
                for code in words:
                    mask = {k for k, v in zip(ext, code) if v}
                    u, base, secondary = price(m, plan, mask, width)
                    points = {x: chart(n, m, plan, x, mask, width)[0] for x in assignments(n)}
                    assert all(dot(p, u) == 9*m+2 for p in points.values())
                    cols = coefficients(points, n)
                    for v in cols.values():
                        # Rebuild 4*v using the tied segment generators.
                        assert dot(v, u) == 0
                        rebuilt = Counter()
                        for k, z in v.items():
                            if k != 'aggregate':
                                rebuilt[k] += 4*z
                                rebuilt['aggregate'] -= u[k]*z
                        assert rebuilt == Counter({k: 4*a for k, a in v.items()})
                    if mask:
                        # Turn off both reader-link exits in the all-ones point.
                        # Keep the external pair. Only the source binding fails.
                        row = next(iter(mask))
                        a, b = plan[2][row][:2]
                        p = Counter(points[frozenset(range(1, n+1))])
                        for r in (a, b):
                            p[out(r, r//3)] -= 1
                            p['z', r] -= 1
                        p[pair(a, b)] += 1
                        assert dot(p, base) == 9*m//2 and dot(p, secondary) == 1
                        assert dot(p, u) == 9*m+1
                    tested += len(points)
    print("constant scores and aligned generators", tested)


def local():
    # Assume the external pair is used. Endpoint groups may be split
    # between the gate and its adjacent reader/source copy. A disagreement
    # inside an adjacent link costs at least one. Check both penalties.
    ties = 0
    for reader, source, ga, gb, flag in product((0, 1), repeat=5):
        fail = ((1-ga)+(1-gb)+(reader != ga)+(source != gb)+(source != flag))
        win = 1-reader*flag
        assert win <= fail
        ties += (fail == win == 1)
    assert ties > 0
    print("local packet states", 32, "one-unit obstructions", ties)


def rank(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    if not a:
        return 0
    p = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(p, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[p], a[pivot] = a[pivot], a[p]
        for i in range(p+1, len(a)):
            if a[i][j]:
                scale = a[i][j]/a[p][j]
                a[i] = [u-scale*v for u, v in zip(a[i], a[p])]
        p += 1
    return p


def quotient():
    rng = Random(613)
    for size in range(1, 9):
        for trial in range(12):
            width = size+2
            basis = [tuple(int(j == k) for j in range(width)) for k in range(width)]
            w = basis[:2]
            chosen = list(basis[2:])
            for j in range(size):
                c = [rng.randrange(-2, 3) for _ in range(width)] if trial else [0]*width
                v = chosen[j]
                chosen[j] = c
                if rank(w+chosen) < width:
                    chosen[j] = [a+b for a, b in zip(c, v)]
                assert rank(w+chosen) == width
    print("quotient switch tables", 8*12)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    local()
    checks()
    quotient()
