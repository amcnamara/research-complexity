"""Block loss, port counts and an interval encoding of true physical labels."""
from collections import defaultdict
from itertools import combinations
from math import comb, exp
from random import Random

from layout import sizes, at_first, left, pack


def encode(n, b, layer, spoiled, path):
    # Describe one path just by local block masks and at most two intervals
    # of unspoiled labels per chunk. Decode without reading the external rows.
    width = 4*n
    k0 = sizes(n)[2]
    chunks = sorted({j//width for j in path})
    assert len(chunks) <= 20
    code = []
    for chunk in chunks:
        start, stop = chunk*width, min((chunk+1)*width, k0)
        indices = range(start//b, (stop-1)//b+1)
        assert len(indices) <= (width+b-1)//b+1
        mask = tuple((layer, r) in spoiled for r in indices)
        intervals = []
        previous = False
        for j in range(start, stop):
            if (layer, j//b) in spoiled:
                continue
            if j in path:
                if previous:
                    intervals[-1][1] = j
                else:
                    intervals.append([j, j])
            previous = j in path
        assert len(intervals) <= 2
        code.append((chunk, mask, intervals))

    decoded = set()
    for chunk, mask, intervals in code:
        origin = chunk*width//b
        for lo, hi in intervals:
            decoded.update(j for j in range(lo, hi+1) if not mask[j//b-origin])
    assert decoded == path


def test(n, k, rows):
    a, q, k0, _ = sizes(n)
    b = min(n, k//k0)
    assert b and len(set(rows)) == len(rows) == 2*q
    spoiled = set()
    for row in rows:
        l, j = divmod(row//3, k0)
        if l < b:
            spoiled.add((l, j//b))
    loss = defaultdict(int)
    for l, block in spoiled:
        loss[l] += min(b, k0-b*block)
    assert sum(loss.values()) <= 2*q*b
    layer = next(l for l in range(b) if loss[l] <= 2*q)
    offset = layer*k0
    selected = [j for j in range(k0) if (layer, j//b) not in spoiled][:(n+1)*a]
    assert len(selected) == (n+1)*a
    actual = {offset+j for j in selected}
    assert not actual.intersection(r//3 for r in rows)

    # At the specified switch count, the two sides' demands agree.
    wanted = q + sum(not left(r, 0, k) for r in rows) - (n+1)
    jumps = sorted(actual | {r//3 for r in rows if r%3 == 2 and r//3 < k})
    h = jumps[wanted-1]+1 if wanted else 0
    rich = [j for j in selected if offset+j < h]
    rest = [j for j in selected if offset+j >= h]
    demand = [-1]*(n+1)
    for (i, j), r, s in zip(combinations(range(n+1), 2), rows[::2], rows[1::2], strict=True):
        demand[i] += at_first(i, j, n) + (not left(r, h, k))
        demand[j] += (not at_first(i, j, n)) + (not left(s, h, k))
    assert sum(demand) == len(rich) and 0 <= min(demand) <= max(demand) <= a
    hi = pack(rich, demand, n)
    lo = pack(rest, [a-v for v in demand], n)
    paths = [set(x+y) for x, y in zip(hi, lo, strict=True)]
    assert set.union(*paths) == set(selected)
    for i, path in enumerate(paths):
        assert len(path) == a
        ports = [3*(offset+j)+s for j in path for s in range(3)]
        red = sum(left(r, h, k) for r in ports)-(a-1)
        assert red == demand[i]+1
        assert len(ports)-2*(a-1)-red == 2*n-red
        encode(n, b, layer, spoiled, path)
    return layer


if __name__ == "__main__":
    rng = Random(15116)
    total = paths = forced = 0
    for n in (*range(3, 13), 16, 25, 32, 50):
        a, q, k0, _ = sizes(n)
        for b in sorted({1, 2, 3, (n+1)//2, n-1, n}):
            k = b*k0+rng.randrange(k0)
            m = (k+3)//4*4
            # Hit enough full blocks that only the last layer is usable.
            hard = [3*(l*k0+b*j)+2 for l in range(b-1) for j in range(2*q//b+1)]
            assert len(hard) <= 2*q and b*(2*q//b+1) <= k0
            hard += list(range(3*m, 3*m+2*q-len(hard)))
            assert test(n, k, hard) == b-1
            forced += 1
            samples = [list(range(2*q)), list(range(3*m, 3*m+2*q))]
            samples += [[3*j+s for j in range(2*q)] for s in range(3)]
            samples += [rng.sample(range(9*m//2), 2*q) for _ in range(7)]
            for rows in samples:
                test(n, k, rows)
            total += len(samples)+1
            paths += (len(samples)+1)*(n+1)
            # Exact product estimate before replacing it by an exponential.
            assert comb(k-a, 2*q)*k**(2*q) <= comb(k, 2*q)*(k-a)**(2*q)
            assert (1-a/k)**(2*q) <= exp(-2*q*a/k)+1e-12
    print("layers tested", total, "forced last layers", forced, "decoded paths", paths)
