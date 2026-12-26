"""Verify arbitrary mixed matching coefficients and the cone count (17)."""
from itertools import combinations, permutations
from functools import cache
from math import comb


def submasks(z):
    sub = z
    while True:
        yield sub
        if not sub:
            return
        sub = (sub-1) & z


def circuits(m):
    # Each simple even cycle has two alternating supports. If present,
    # the side with larger total lifting height cannot be a lower face.
    out = set()
    for k in range(2, m+1):
        for r in permutations(range(m), k):
            if r[0] != min(r):
                continue
            for c in permutations(range(m), k):
                x = sum(1 << (a*m+b) for a, b in zip(r, c))
                y = sum(1 << (a*m+b) for a, b in zip(r, c[1:]+c[:1]))
                out.add((x | y, max(x, y)))
    return sorted(out)


def orbit(m, p, maps):
    # Row and column permutations, without using complementation.
    return {sum(target[i] for i in range(m*m) if p >> i & 1)
            for target in maps}


def components(m, graph):
    sets = [{i} for i in range(2*m)]
    for i in range(m*m):
        if graph >> i & 1:
            a, b = i//m, m+i%m
            join = sets[a] | sets[b]
            for j in join:
                sets[j] = join
    return len({min(c) for c in sets})


def check(m):
    columns = range(m)
    pi = list(permutations(columns))
    maps = [tuple(1 << (m*r[i]+c[j]) for i in columns for j in columns)
            for r in pi for c in pi]
    match = [sum(1 << (m*i+j) for i, j in enumerate(c)) for c in pi]
    full = (1 << (m*m)) - 1
    union = [0] * (full+1)
    for p in match:
        for mask in submasks(full ^ p):
            union[p | mask] |= p

    @cache
    def cell(g):
        # Positive weights on exactly the graph iff every edge is
        # in a perfect matching. Dimension by vertex incidence rank.
        if not g or union[g] != g:
            return 0
        dim = g.bit_count() - 2*m + components(m, g)
        assert dim >= 0
        return (-1)**dim

    cycles = circuits(m)
    total = reps = cases = zeros = peak = proper = 0
    first = (1 << m) - 1
    rowpeak = rowcount = rowmass = 0
    seen = set()
    example = None
    for p in range(full+1):
        if p in seen:
            continue
        related = orbit(m, p, maps)
        assert not (seen & related)
        seen.update(related)
        reps += 1

        # Direct finite differences over all optional sets.
        rest = full ^ p
        direct = {n: int(bool(union[p | n])) for n in submasks(rest)}
        for i in range(m*m):
            e = 1 << i
            if e & rest:
                for n in submasks(rest ^ e):
                    direct[n | e] = direct[n] - direct[n | e]

        # Lift each edge to its own power of two. Each cone face is a
        # subset containing no larger alternating side of a cycle.
        banned = [b for mask, b in cycles if p & mask == mask]
        faces = [f for f in submasks(p)
                 if not any(f & b == b for b in banned)]
        d = 2*m - components(m, p) - 1
        if d < 0:
            assert faces == [0]
        else:
            assert max(f.bit_count() for f in faces) == d+1
            assert sum(f.bit_count() == d+1 for f in faces) <= comb(d, d//2)
            assert len(faces) <= 1 << (2*d+1)
        winning = any((p >> (m*i)) & first == first for i in columns)
        for n, val in direct.items():
            cases += 1
            total += len(related)
            euler = (-1)**n.bit_count() * sum(cell(n | f) for f in faces)
            assert val == euler
            assert abs(val) <= len(faces)
            if not val:
                zeros += len(related)
            else:
                assert union[p | n]
                assert not any(mask.bit_count() == 4 and
                               (p & mask) in (b, mask ^ b) and
                               (p | n) & mask == mask
                               for mask, b in cycles)
            peak = max(peak, abs(val))
            if p and n and p | n != full and abs(val) > proper:
                proper, example = abs(val), (p, n, val)
            if winning:
                rowpeak = max(rowpeak, abs(val))
                if val:
                    assert (p | n).bit_count() >= 2*m-1
                if n == rest:
                    rowcount += len(related)
                    rowmass += val * len(related)
    assert len(seen) == full+1
    assert total == 3**(m*m)
    assert rowcount == 2**(m*m) - (2**m-1)**m
    assert rowmass == (-1)**(m+1)
    print("m, P classes, tested, total, zero, peak, row peak, proper peak, example",
          m, reps, cases, total, zeros, peak, rowpeak, proper, example)


if __name__ == "__main__":
    for side in range(1, 5):
        check(side)
