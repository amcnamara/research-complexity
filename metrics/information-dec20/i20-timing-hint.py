"""Finite subset counts, exact lotteries and a deterministic hint protocol."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, log2
from random import Random


def masks(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def check_counts():
    """Enumerate all request sizes and occurrence thresholds, including r>k."""
    cases = 0
    for n in range(1, 10):
        for k in range(n + 1):
            block = 2**k - 1
            for l in range(1, n + 1):
                requests = masks(n, l)
                for r in range(l + 1):
                    actual = sum((s & block).bit_count() >= r for s in requests)
                    double = sum(comb((s & block).bit_count(), r) for s in requests)
                    upper = comb(k, r) * comb(n-r, l-r)
                    assert actual <= double == upper
                    assert upper * comb(n, r) == comb(n, l)*comb(l, r)*comb(k, r)
                    cases += 1
    return cases


def lotteries():
    rng = Random(21)
    n, l, k = 8, 3, 5
    blocks = masks(n, k)
    requests = masks(n, l)
    q = Q(1, 5)
    p = Q(1, len(blocks))
    worst = 1
    for s in requests:
        # First pack the blocks covering this request. Then admit joint
        # failures as long as every nonempty subset constraint survives.
        sublists = [i for i in range(1, 2**n) if i & s == i]
        cap = {i: q**i.bit_count() for i in sublists}
        rng.shuffle(blocks)
        accepted = {}
        for b in blocks:
            used = [i for i in sublists if i & b == 0]
            w = min([p]+[cap[i] for i in used])
            accepted[b] = w
            for i in used:
                cap[i] -= w
        assert all(sum(w for b, w in accepted.items() if not b & i)
                   <= q**i.bit_count() for i in sublists)
        part = sum(w for b, w in accepted.items() if (s & b).bit_count() >= 2)
        assert part >= sum(accepted.values())-comb(l, 2)*q**2 > 0
        worst = min(worst, part)
    assert len(requests)*worst <= comb(k, 2)*comb(n-2, l-2)
    return worst


def cover():
    """Greedy concrete code with deterministic hint and all fair masks."""
    n, l, k = 7, 2, 4
    requests = masks(n, l)
    options = masks(n, k)
    remaining = set(requests)
    hint = {}
    chosen = []
    while remaining:
        block = max(options, key=lambda b: sum((s & b) == s for s in remaining))
        covered = {s for s in remaining if s & block == s}
        assert covered
        hint.update(dict.fromkeys(covered, len(chosen)))
        chosen.append(block)
        remaining -= covered
    total = 0
    for s in requests:
        block = chosen[hint[s]]
        assert block & s == s
        # At every input recover the nonerased coordinates. Also check
        # the no-erasure identity target on the full block mask.
        pos = [i for i in range(n) if block >> i & 1]
        for word in range(2**n):
            counts = {s & mask: 0 for mask in range(2**n)}
            for mask in range(2**k):
                reveal = sum(1 << i for j, i in enumerate(pos) if mask >> j & 1)
                sent = word & reveal
                assert sent & s == word & reveal & s
                counts[reveal & s] += 1
                total += 1
            assert set(counts.values()) == {2**(k-l)}
    return len(chosen), total


def entropy(x):
    return -x*log2(x)-(1-x)*log2(1-x) if 0 < x < 1 else 0


def remaining(rho, u):
    lo, hi = rho, 1.0
    for _ in range(60):
        a = (lo+hi)/2
        needed = (entropy(rho)-a*entropy(rho/a))/rho if rho else -log2(a)
        if needed > u:
            lo = a
        else:
            hi = a
    return hi


if __name__ == "__main__":
    print("Volume controls:", check_counts())
    print("Minimum near-cover mass:", lotteries())
    print("Blocks and word/mask checks:", cover())
    for rho in (0, .25, .5, .75):
        print(rho, [round(remaining(rho, u), 6) for u in (0, .5, 1, 2)])
