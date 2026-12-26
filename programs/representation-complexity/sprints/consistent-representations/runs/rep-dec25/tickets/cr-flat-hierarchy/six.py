"""Incidence and cap checks for six.md. No external dependencies."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

G = set(range(16))


def parity(x):
    return x.bit_count() % 2


def is_plane(points):
    return len(points) == 4 and not (
        (p := list(points))[0] ^ p[1] ^ p[2] ^ p[3]
    )


def geometry():
    sides = [
        {x for x in G if parity(x & a) == z}
        for a in range(1, 16)
        for z in range(2)
    ]
    good = cuts = 0
    for six in combinations(G, 6):
        if len({i ^ j for i, j in combinations(six, 2)}) != 15:
            continue
        good += 1
        s = set(six)
        big = [h for h in sides if len(h & s) == 4]
        assert len(big) == 15
        assert all(len(h & s) in (2, 4) for h in sides)
        assert all(sum(i in h for h in big) == (10 if i in s else 6) for i in G)
        for d in range(1, 16):
            cuts += 1
            cells = {min(i, i ^ d) for i in G}
            weights = {i: len({i, i ^ d} & s) for i in cells}
            (heavy,) = [i for i in cells if weights[i] == 2]
            middle = {i for i in cells if weights[i] == 1}
            assert is_plane(middle) and is_plane(cells - middle)
            transverse = [
                set(h) for h in combinations(cells, 4)
                if heavy in h and is_plane(h) and set(h) & middle
            ]
            assert len(transverse) == 6
            count = Counter(i for h in [middle] + transverse for i in h)
            # Mass 3/25 per plane plus 4/25 on uniform.
            for i in cells:
                assert Fraction(3 * count[i], 100) + Fraction(4, 200) == (
                    weights[i] * Fraction(1, 10) + (2 - weights[i]) * Fraction(1, 25)
                )
    return good, cuts


def packets():
    # Two sites in each of four blocks, one group per basis vector.
    cases = 0
    for u, v in combinations(range(1, 16), 2):
        used = {j: [] for j in range(4)}
        for direction in (u, v):
            for j in range(4):
                if direction >> j & 1:
                    used[j].append(direction)
        groups = {
            a: [2*j + used[j].index(a) for j in range(4) if a in used[j]]
            for a in (u, v)
        }
        masks = [sum(1 << i for i in g) for g in groups.values()]
        pivots = sum(1 << g[0] for g in groups.values())
        seen = set()
        for base in range(256):
            if pivots & base:
                continue
            cases += 1
            for a, b in product(range(2), repeat=2):
                x = base ^ (a * masks[0]) ^ (b * masks[1])
                assert x not in seen
                seen.add(x)
                delta = sum(parity((x ^ base) & (3 << (2*j))) << j for j in range(4))
                assert delta == (a*u) ^ (b*v)
        assert len(seen) == 256
    return cases


def check_pair_inequalities():
    # Ordered pairs from all words, including the two-word-per-block case.
    s = {1, 2, 3, 4, 8, 12}
    checked = 0
    for n in (1, 2):
        labels = [sum(parity((x >> (n*j)) & ((1 << n)-1)) << j for j in range(4))
                  for x in range(1 << (4*n))]
        for seed in (1, 2, 5):
            # exp(log(2) * q) for an integer-valued quadratic on bits.
            def weight(x):
                bits = [x >> j & 1 for j in range(4*n)]
                q = sum(bits[i]*bits[j]*((i*seed+3*j+seed)%5-2)
                        for i in range(4*n) for j in range(i, 4*n))
                return 1 << (q + 32*n*n)

            values = [weight(x) for x in range(len(labels))]
            for t in (min(values), sorted(values)[len(values)//2], max(values)):
                full = Counter()
                clipped = Counter()
                for i, mass in zip(labels, values, strict=True):
                    full[i] += mass
                    clipped[i] += min(t, mass)
                left = right = capped = outside = 0
                done = set()
                for e, d in enumerate(labels):
                    if not d:
                        continue
                    i = next(y for y in sorted(s) if y ^ d in s)
                    if d not in done:
                        done.add(d)
                        left += clipped[i] * clipped[i ^ d]
                        for a in G - s:
                            if (a ^ d) > a and (a ^ d) not in s:
                                right += full[a]*full[a ^ d]
                    for x, a in enumerate(labels):
                        w = values[x]*values[x ^ e]
                        if a == i:
                            capped += min(w, t*t)
                        if a not in s and a ^ d not in s and (a ^ d) > a:
                            outside += w
                assert left <= capped and right == outside
                assert left == sum(clipped[i]*clipped[j] for i, j in combinations(s, 2))
                assert right == sum(full[i]*full[j] for i, j in combinations(G-s, 2))
                checked += 1
    return checked


if __name__ == "__main__":
    print("sets and nonzero directions:", geometry())
    print("packet restrictions:", packets())
    print("weighted pair expansions:", check_pair_inequalities())
