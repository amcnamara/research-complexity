"""Integer inventory transfer for a supplied component and decomposition."""
from itertools import product
from math import lcm


def vec(base, generators, multiplicities):
    return tuple(x + sum(v[i]*t for v, t in zip(generators, multiplicities))
                 for i, x in enumerate(base))


def thin(counts, keep):
    """The carry lemma in Bundles.lean."""
    total = sum(counts)
    assert 0 <= keep <= total
    if not total:
        return counts
    chosen = []
    rem = 0
    for count in counts:
        used, rem = divmod(keep*count+rem, total)
        assert 0 <= used <= count and abs(used*total - keep*count) < total
        chosen.append(used)
    assert rem == 0 and sum(chosen) == keep
    return chosen


def transfer(base, generators, counts, cap, p, target):
    masses = [sum(v) for v in generators]
    assert p > 0 and all(d > 0 and p % d == 0 for d in masses)
    widths = [p//d for d in masses]
    free = [max(0, (t-cap)//w) for t, w in zip(counts, widths)]
    tail = [t-w*k for t, w, k in zip(counts, widths, free)]
    floor = sum(vec(base, generators, tail))
    limit = sum(base) + (cap+1)*len(masses)*p
    assert floor <= limit
    old = vec(base, generators, counts)
    n0 = sum(old)
    assert n0 > limit and target >= floor and (target-n0) % p == 0
    keep = (target-floor)//p
    if target <= n0:
        selected = thin(free, keep)
    else:
        selected = free.copy()
        i = next(i for i, k in enumerate(selected) if k > 0)
        selected[i] += keep-sum(free)
    new_counts = [u + w*k for u, w, k in zip(tail, widths, selected)]
    new = vec(base, generators, new_counts)
    assert sum(new) == target
    assert all(min(x, cap) == min(y, cap) for x, y in zip(old, new))
    assert sum(abs(x-y) for x, y in zip(old, new)) == abs(n0-target)
    if target <= n0:
        assert sum(abs(n0*y-target*x) for x, y in zip(old, new)) <= (
            n0*(2*floor+len(masses)*p))
    return new


def examples():
    out = transfer((1, 0, 0), [(0, 1, 0), (0, 0, 1)], [12, 12], 2, 1, 16)
    assert out == (1, 7, 8)
    print("One isolate and cycle types", (1, 12, 12), "to", out)
    tests = 0
    for sizes in [(1, 2, 3), (2, 3, 4), (2, 3, 5), (3, 5, 7), (1, 1, 1)]:
        p = lcm(*sizes)
        for cap in (1, 2, 7):
            for choices in product((0, 1, 3, 20), repeat=3):
                s, t, u = sizes
                v = [(0, s-1, 1, 0), (0, 0, t, 0), (0, 0, 0, u)]
                base = (1, 0, 0, 0)
                counts = [q*(p//r)+i for i, (r, q) in enumerate(zip(sizes, choices))]
                big = sum(vec(base, v, counts))
                limit = 1+(cap+1)*3*p
                if big <= limit:
                    continue
                for goal in range(big-(big-limit)//p*p, big+3*p, p):
                    transfer(base, v, counts, cap, p, goal)
                    tests += 1
    print("Bundle transfers", tests)
    roundings = 0
    for counts in product(range(6), repeat=4):
        for k in range(1+sum(counts)):
            thin(counts, k)
            roundings += 1
    print("Roundings", roundings)


def image():
    # The difference in the last m payload bits is the odd part of the period.
    checked = 0
    for p in range(1, 258):
        odd = p//(p & -p)
        m = max(1, (2*odd-1).bit_length(), (p & -p).bit_length()-1)
        a = m+1
        for x in range(1, 2**m, 2):
            z = x+odd if x+odd < 2**m else x-odd
            assert 0 <= z < 2**m and z % 2 == 0 and (2**a*(z-x)) % p == 0
            checked += 1
    print("Odd payloads with nearby even representatives", checked)


if __name__ == "__main__":
    examples()
    image()
