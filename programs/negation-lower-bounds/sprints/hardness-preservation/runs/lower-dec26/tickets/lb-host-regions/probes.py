"""Count completions even when the exterior probe tree sees the enlargement."""
from itertools import combinations
from math import comb


def masks(positions, t):
    return [sum(1 << i for i in group) for group in combinations(positions, t)]


def simulate(n, k, a, t, e, h, odds):
    inside, outside = range(a), range(a, n)
    additions = masks(inside, t)
    images = masks(range(n), k)
    inside_mask = (1 << a) - 1
    assert t + h <= k and e <= n - a and h <= e
    # Every leaf selects a t-set of the enlarged interior if one exists.
    def run(full, exterior):
        pool = list(outside)
        value, hits, queried, until = full, 0, [], None
        for step in range(e):
            i = pool.pop(value % len(pool))
            bit = (exterior >> i) & 1
            queried.append((i, bit))
            hits += bit
            value = value * 5 + bit + i
            if hits == h and until is None:
                until = tuple(queried)
        choices = [u for u in additions if not u & ~full]
        return (choices[value % len(choices)] if choices else 0,
                tuple(queried), until)
    small = large = multiple = truncated = 0
    for full in range(1 << n):
        leaves = set()
        prefixes = set()
        for raw in range(1 << (n - a)):
            chosen, trace, start = run(full, raw << a)
            assert len({x for x, _ in trace}) == e
            if start:
                prefixes.add(start)
            else:
                leaves.add((trace, chosen))
        assert len(prefixes) == comb(e, h)
        truncated += len(prefixes)
        for j in range(h):
            assert sum(sum(b for _, b in key) == j for key, _ in leaves) == comb(e, j)
    for r in range(1 << n):
        for s in images:
            eligible = [u for u in additions if not u & ~s and not u & r]
            # K can be an arbitrary subset of the part of S outside R.
            ext = s & ~inside_mask & ~r
            for add in eligible:
                full = r | add
                possible = set()
                for k_ext in range(1 << (n - a)):
                    oracle = k_ext << a
                    if oracle & ~ext:
                        continue
                    chosen, trace, start = run(full, oracle)
                    if chosen != add:
                        continue
                    assert r == full & ~chosen
                    record = start if start else trace
                    evidence = sum(1 << i for i, bit in record if bit)
                    assert not evidence & ~s and not evidence & add
                    possible.add(start is not None)
                w = odds ** (n - r.bit_count())
                multiple += len(possible) == 2
                small += (False in possible) * w
                large += (True in possible) * w
    total = (odds + 1) ** n * len(images)
    # Scale both bounds by n^(t+h) for exact integer arithmetic.
    common = total * (odds*k) ** t
    assert small * n ** (t+h) <= common * sum(
        comb(e, j) * k ** j * n ** (h-j) for j in range(h))
    assert large * n ** (t+h) <= common * comb(n, t) * comb(e, h) * k ** h
    return total, small, large, multiple, truncated


if __name__ == "__main__":
    print("mass, short, long, both (unweighted), stopped prefixes")
    for config in [(6, 3, 3, 1, 3, 2, 2), (7, 4, 3, 2, 4, 2, 3),
                   (8, 5, 4, 2, 3, 1, 5)]:
        result = simulate(*config)
        assert min(result) > 0
        print(*result)
