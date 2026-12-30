"""Exact small checks for strict profiles. Uses only the standard library."""
from itertools import permutations, product


def hinge(t):
    return max(0, t)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def star(a, u, v):
    return max(sum(map(hinge, a)), u + sum(hinge(t + z) for t, z in zip(a, v)))


def responses():
    isolated = rays = 0
    for s in range(1, 9):
        v = [2**i for i in range(s)]
        words = list(product((0, 1), repeat=s))
        for x in words:
            for w in words:
                t = dot(w, v) - dot(x, v)
                jump = hinge(t + 1) + hinge(t - 1) - 2 * hinge(t)
                assert jump == int(w == x)
                isolated += 1
            a = [2*t - 1 for t in x]
            scale = 4 * 2**s
            base = [scale*t for t in a]
            for step in (-1, 0, 1):
                u = step - dot(x, v)
                for b in (v, [-t for t in v], a):
                    moved = [t + d for t, d in zip(base, b)]
                    assert star(moved, u, v) - star(base, 0, [0]*s) == dot(x, b) + hinge(step)
                    rays += 1
    return isolated, rays


def records(z, variant):
    # Each operand is zero or a nonnegative signed coordinate reading.
    # Ordering the absolute values in a fixed orthant exhausts the open cells.
    signs = []

    def pair(a, b):
        signs.append((a > b) - (a < b))
        gap = hinge(a - b)
        return a - gap, b + gap

    p = [hinge(t) for t in z]
    n = [hinge(-t) for t in z]
    if variant == 0:
        for t in p:
            pair(t, 0)
    elif variant == 1:
        lo, hi = pair(p[0], p[1])
        pair(lo, 0)
        pair(hi, p[0])
        pair(n[0], n[1])
    else:
        lo, hi = pair(p[0], n[-1])
        for i in range(1, len(z)):
            lo, hi = pair(lo if (variant >> i) & 1 else hi, p[i])
        pair(lo, n[0])
        pair(hi, p[-1])
    return tuple(signs)


def incidence(s, variant):
    table = {}
    for orthant in product((-1, 1), repeat=s):
        table[orthant] = {
            records([a*b for a, b in zip(orthant, order)], variant)
            for order in permutations(range(1, s+1))
        }
    all_rows = set.union(*table.values())
    strict = {r: sum(t != 0 for t in r) for r in all_rows}
    j = max(strict.values())
    total = extended = 0
    for leafset in table.values():
        assert len(leafset) <= 2**j
        for leaf in leafset:
            weight = sum(2**strict[r] for r in all_rows
                         if all(not a or a == b for a, b in zip(r, leaf)))
            assert weight <= 3**strict[leaf]
            total += weight
    for r in all_rows:
        k = strict[r]
        count = sum(any(all(not a or a == b for a, b in zip(r, leaf))
                        for leaf in leafset) for leafset in table.values())
        assert count * 2**k >= 2**s
        extended += count * 2**k
    assert len(all_rows)*2**s <= extended <= total <= 2**s*6**j
    return len(all_rows), sum(map(len, table.values()))


if __name__ == "__main__":
    print("isolations, rays", responses())
    tests = [incidence(s, variant) for s in range(2, 6) for variant in range(2**s)]
    print("graphs, profiles, orthant leaves", len(tests), *map(sum, zip(*tests)))
