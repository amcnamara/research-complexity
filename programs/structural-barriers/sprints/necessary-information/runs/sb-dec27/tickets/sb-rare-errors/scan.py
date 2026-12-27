"""Run with python3 -B scan.py. Small gates, then actual seed families.

The graph uses the gate numbering convention of the pinned sb-missing-wires
diagrams.py. A number smaller than 2 is a terminal. Each larger number
names a triple (wire, zero-child, one-child). Children precede parents.
"""

from itertools import combinations, product


def lines(q, c):
    """Tiny prime fields or polynomial bases over the two-element field."""
    assert 0 < c <= q
    if q in (2, 3):
        add = lambda a, b: (a + b) % q
        mul = lambda a, b: (a * b) % q
    else:
        modulus = {16: 0b10011, 64: 0b1000011}[q]
        add = int.__xor__

        def mul(a, b):
            z = 0
            while b:
                if b & 1:
                    z ^= a
                b >>= 1
                a <<= 1
                if a & q:
                    a ^= modulus
            return z

    for a, b in product(range(q), repeat=2):
        yield tuple(u*q + add(mul(u, a), b) for u in range(c))


def compile_scan(n, positions, width):
    c = len(positions)
    assert len(set(positions)) == c and c % width == 0
    rest = sorted(set(range(n)) - set(positions))
    assert len(rest) == n-c
    h, trials = 1 << n, c//width
    gates = [0, 1]

    def put(wire, lo, hi):
        assert 0 <= wire < 2*n+h and 0 <= min(lo, hi) <= max(lo, hi) < len(gates)
        gates.append((wire, lo, hi))
        return len(gates)-1

    def discard(cells, dest):
        for i in reversed(cells):
            dest = tuple(put(2*n+i, v, v) for v in dest)
        return dest

    def parity(wire, low, high):
        return tuple(put(wire, low[f], high[1-f]) for f in range(2))

    def bucket(i):
        for r in range(trials):
            if all((i >> p) & 1 == 0 for p in positions[r*width:(r+1)*width]):
                return r
        return trials

    pools = [[] for _ in range(trials+1)]
    for i in range(h):
        pools[bucket(i)].append(i)
    prefix_mask = sum(1 << p for p in positions)
    suffix = (0, 1)

    def compare(j, k):
        if k == len(rest):
            return tuple(put(2*n+j, suffix[0], suffix[f]) for f in range(2))
        p = rest[k]
        left, right = compare(j, k+1), compare(j | (1 << p), k+1)
        return tuple(put(n+p, put(p, left[f], left[0]), put(p, right[0], right[f]))
                     for f in range(2))

    def select(r):
        allowed = sorted({i & prefix_mask for i in pools[r]})
        targets = {j: compare(j, 0) for j in allowed}

        def tree(j, k):
            if k == c:
                if j in targets:
                    zero, one = targets[j]
                    return one, zero
                no = targets[allowed[0]][0]
                return no, no
            p = positions[k]
            return parity(n+p, tree(j, k+1), tree(j | (1 << p), k+1))

        dest = tree(0, 0)
        for p in reversed(positions[(r+1)*width:]):
            dest = parity(p, dest, dest)
        return dest

    # Reverse the bucket order so that all later scans are already shared.
    nxt = select(trials)
    suffix = discard(pools[trials], suffix)
    for r in reversed(range(trials)):
        success = select(r)
        suffix = discard(pools[r], suffix)
        failure = discard(pools[r], nxt)
        for p in reversed(positions[r*width:(r+1)*width]):
            success, failure = parity(p, success, failure), parity(p, failure, failure)
        nxt = success
    assert len(gates) <= 20*h+2
    return gates, nxt[0], max(map(len, pools))-1


def audit(n, gates, start, s):
    """All graph paths, including paths not used by the truth-table replay."""
    past, depth = {start: 0}, {start: 0}
    for v in range(start, 1, -1):
        if v in past:
            wire, lo, hi = gates[v]
            assert past[v] >> wire & 1 == 0
            for w in (lo, hi):
                past[w] = past.get(w, 0) | past[v] | (1 << wire)
                depth[w] = min(depth.get(w, 2*n+(1 << n)), depth[v]+1)
    must = [0, 0]
    for wire, lo, hi in gates[2:]:
        must.append((must[lo] & must[hi]) | (1 << wire))
    assert must[start] & ((1 << (2*n))-1) == (1 << (2*n))-1
    for terminal in (0, 1):
        assert depth[terminal] >= 2*n+(1 << n)-s


def responses(n, gates, start):
    """For every address pair, symbolically return zero or the only observed cell.

    Compress equal-edge table reads for this check only. If a table reply
    matters, verify both children lead directly to their respective terminals
    after compression. This covers every table at once.
    """
    jump = [0, 1]
    for v in range(2, len(gates)):
        w, lo, hi = gates[v]
        jump.append(jump[lo] if w >= 2*n and lo == hi else v)
    for z in range(1 << (2*n)):
        v = jump[start]
        while v >= 2:
            wire, lo, hi = gates[v]
            if wire >= 2*n:
                assert (jump[lo], jump[hi]) == (0, 1)
                yield z, wire-2*n
                break
            v = jump[hi if z >> wire & 1 else lo]
        else:
            assert v == 0
            yield z, None


def small(q):
    n, h = q*q, 1 << (q*q)
    errors = bytearray(h*h)
    for positions in lines(q, q):
        gates, start, s = compile_scan(n, positions, 1)
        assert s == h//2-1
        audit(n, gates, start, s)
        mask = sum(1 << p for p in positions)
        for z, ans in responses(n, gates, start):
            x, i = z % h, z//h
            if x == i:
                assert ans == i
            elif ans is not None:
                assert ans == i and (x ^ i) & ~mask == 0 and (x ^ i).bit_count() % 2 == 0
                errors[z] += 1
    assert max(errors) <= 1
    if q == 3:
        assert max(errors) == 1
    print("small", n, "bits", len(gates), "gates", n*h*h, "address/seed triples",
          sum(errors), "pairs admitting error", max(errors), "worst bad seeds")


def actual(t):
    q, r = 1 << (2*t), 1 << t
    n, trials = q*q, 3*t*(1 << (t-2))
    c = t*trials
    assert c <= q and r*(r-1)**trials <= r**trials
    assert trials > 4 and (r-1)**4 >= n//4
    # The first four chunks can reach this many distinct projected summaries.
    seen = bytearray(n*n)
    pairs = 0
    for row in lines(q, c):
        assert len(set(row)) == c
        for u, v in combinations(row, 2):
            assert 0 <= u < v < n
            k = u*n+v
            assert not seen[k]
            seen[k] = 1
            pairs += 1
        # The all-zero word and a word with just the last two positions
        # flipped have even difference and lie in the first bucket.
        diff = (1 << row[-1]) | (1 << row[-2])
        assert diff.bit_count() == 2 and all((diff >> p) & 1 == 0 for p in row[:t])
    assert pairs == n*c*(c-1)//2
    print("actual t", t, n, "seeds", c, "positions", pairs, "distinct pairs",
          (r-1)**4, "amplified states")


if __name__ == "__main__":
    for q in (2, 3):
        small(q)
    for t in (2, 3):
        actual(t)
