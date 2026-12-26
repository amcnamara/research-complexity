"""Finite controls for changing witnesses, coverage and the limited moment."""

from itertools import combinations
from math import comb


def subsets(x, size):
    bits = [1 << i for i in range(x.bit_length()) if x & (1 << i)]
    for choice in combinations(bits, size):
        yield sum(choice)


def mask(seq):
    result = 0
    for i in seq:
        result |= 1 << i
    return result


def affine(m, k):
    return [tuple((a * i + b) % m for i in range(1, k + 1))
            for a in range(m) for b in range(m)]


def test_menu():
    # A toy affine-image function at m = 13. The thresholds below are
    # small-instance analogues, not the asymptotic constants of the proof.
    m, k, p, d = 13, 5, 6, 2
    universe = (1 << m) - 1
    images = sorted({mask(v) for v in affine(m, k) if len(set(v)) >= k / 2})
    assert len(images) == 78
    witnesses = [[s for s in images if s & x == s] for x in range(1 << m)]
    pool = next(r for r in subsets(universe, p) if not witnesses[r])
    overlap = max((s & pool).bit_count() for s in images)
    assert overlap < k
    # Charge every triple. Each pair outside X can be extended to a triple.
    menu = list(subsets(universe, d + 1))
    success = {x: [w for w in menu if witnesses[x & ~w]]
               for x in subsets(universe, p) if witnesses[x]}
    # The number of covered pairs can be read off from the union of
    # the pair sets. A simultaneous change of witness must be possible.
    requests = switched = 0
    for x, valid in success.items():
        requests += comb(m - p, d)
        served = {t for w in valid for t in subsets(w & ~x, d)}
        assert served == set(subsets(universe & ~x, d))
        switched += sum(bool(witnesses[x][0] & w) for w in valid)
    assert switched
    # Refill with the same pool after every step. Enumerate every reachable
    # union and re-padded input until fewer than d fresh challenges remain.
    seen = steps = changed = 0
    for start in images:
        active = {0}
        visited = set()
        while active:
            u = active.pop()
            if u in visited:
                continue
            visited.add(u)
            seen += 1
            old = start & ~u
            remaining = pool | old
            assert witnesses[remaining] and old.bit_count() >= k - overlap
            for x in subsets(remaining, p):
                if not witnesses[x]:
                    continue
                z = universe & ~(u | x)
                size = z.bit_count()
                if size < d:
                    continue
                valid = success[x]
                hits = max((z & w).bit_count() for w in valid)
                assert len(menu) * hits ** d >= size ** d
                # Use all maximizing choices, including those that
                # destroy the first witness in the newly padded input.
                for w in valid:
                    if (z & w).bit_count() != hits:
                        continue
                    steps += 1
                    changed += int(bool(witnesses[x][0] & w))
                    new = u | w
                    assert new != u and witnesses[pool | (start & ~new)]
                    assert (m - new.bit_count()) <= (m - u.bit_count()) - hits
                    if new not in visited:
                        active.add(new)
    assert changed
    print(f"{len(success)} inputs, {requests} requests, {switched} legal changes, "
          f"{seen} union states, {steps} maximal steps, {changed} witness changes")


def test_moment():
    # Count with multiplicity over all polynomials, including constant ones.
    m, k, c = 131, 16, 2
    polys = affine(m, k)
    inspected = tails = 0
    for a in range(1, 6):
        subset = {(a * j + 9) % m for j in range(4)}
        count = tail = 0
        for v in polys:
            count += comb(sum(x in subset for x in v), c)
            tail += int(len(set(v) & subset) >= k // 4)
        assert count == comb(k, c) * len(subset) ** c
        assert tail * comb(k // 4, c) <= count
        assert tail * 4**c <= len(polys)
        inspected += len(polys)
        tails += tail
    assert tails
    print(f"{inspected} polynomial and subset pairs, {tails} large intersections")


if __name__ == "__main__":
    test_menu()
    test_moment()
