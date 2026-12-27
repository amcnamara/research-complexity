"""Finite adverse checks for density.md and control.md. Standard library only."""

from collections import Counter
from dataclasses import dataclass
from itertools import combinations, product
from random import Random


def span(a):
    return max(a) - min(a)


def minspan(a, r):
    sites = sorted(a)
    return min(sites[i + r - 1] - sites[i] for i in range(len(a) - r + 1))


def grid(trials=240):
    """Signed old positions and arbitrary pauses. Count each name only once."""
    rng = Random(144)
    strict, tests = 0, 0
    for it in range(trials):
        M, J, q, W = 5, 4, 6, 1 + it % 11
        x = 0
        prefix = Counter()
        future = Counter()

        def move(edges, t):
            nonlocal x
            for _ in range(t):
                y = x + rng.choice((-1, 1))
                edges[min(x, y)] += 1
                x = y

        copies = [[] for _ in range(M)]
        for j in range(J):
            for i in range(M):
                move(prefix, rng.randrange(25))  # intervening slots
                sites = []
                for _ in range(q):
                    sites.append(x)
                    if j != (i + it) % J or it % 3:
                        move(prefix, rng.randrange(1, 16))
                copies[i].append(sites)
        move(prefix, 31)
        move(future, 300)
        P = sum(prefix.values())
        Y = sum(span(a) for row in copies for a in row)
        assert Y <= P
        C = V = 0
        for shift in range(W):
            for edge, count in prefix.items():
                if (edge + shift + 1) % W == 0:
                    C += count
                    V += min(W, future[edge])
        assert C == P and V == sum(min(W, future[e]) for e in prefix)
        for r in (1, 2, 4, q):
            rho = [min(minspan(a, r) for a in row) for row in copies]
            if r == q:
                assert J * sum(rho) <= Y
            together = 0
            for s in range(W):
                def local(a):
                    c = Counter((z + s) // W for z in a)
                    return max(c.values()) >= r

                together += sum(any(map(local, row)) for row in copies)
            lower = sum(max(0, W - d) for d in rho)
            assert lower <= together <= M * W
            assert J * M * W <= Y + J * together
            strict += lower < together
            tests += 1
    assert 0 < strict < tests
    return tests, strict


def multiply(u, v, j):
    """Polynomial basis in degrees 1, 2, 3, 4."""
    modulus = (0, 3, 7, 11, 19)[j]
    out = 0
    while v:
        if v & 1:
            out ^= u
        v >>= 1
        u <<= 1
        if u >> j:
            u ^= modulus
    return out


def label(w, x, j):
    mask = (1 << j) - 1
    result = 0
    for t in reversed(range(0, w.bit_length(), j)):
        result = multiply(result, x, j) ^ ((w >> t) & mask)
    return result


def projections():
    q = 8
    names = [{(x, label(w, x, 3)) for x in range(q)} for w in range(q * q)]
    assert all(len(a & b) <= 1 for a, b in combinations(names, 2))
    # A second physical occurrence of the same name can add zero bits.
    assert all(len(a & a) == q for a in names)
    rng = Random(7)
    for _ in range(2000):
        team = rng.sample(names, 3)
        subsets = [set(rng.sample(sorted(row), 5)) for row in team]
        assert len(set.union(*subsets)) >= 3 * 5 - 3
    return len(names), 2000


def xor_list(q, shift):
    record, charge = list(range(q)), 0
    half = q // 2
    while half:
        if shift & half:
            for i in range(0, q, 2 * half):
                record[i:i + 2 * half] = (
                    record[i + half:i + 2 * half] + record[i:i + half]
                )
                charge += (2 * half) ** 2
        half //= 2
    assert charge < 2 * q * q
    return record


def batches():
    count = 0
    for j in (1, 2, 3, 4):
        q = 1 << j
        for upper in range(q * q):
            records = [xor_list(q, label(upper << j, x, j)) for x in range(q)]
            output = [(x, records[x][s]) for s in range(q) for x in range(q)]
            assert len(set(output)) == q * q
            for i, (x, z) in enumerate(output):
                assert x == i % q and z == label((upper << j) + i // q, x, j)
            count += 1
    return count


def fixed(lo, hi, value):
    return [(1 << h, value >> h & 1) for h in range(lo, hi)]


def consistent(equations):
    basis = {}
    for m, v in equations:
        while m:
            h = m.bit_length() - 1
            if h not in basis:
                basis[h] = (m, v)
                break
            a, b = basis[h]
            m ^= a
            v ^= b
        if not m and v:
            return False
    return True


def intervals(lo, hi, width):
    while lo < hi:
        free = (hi - lo).bit_length() - 1
        if lo:
            free = min(free, (lo & -lo).bit_length() - 1)
        yield fixed(free, width, lo)
        lo += 1 << free


@dataclass(frozen=True)
class Model:
    d: int
    a: int
    j: int
    mask: int
    seed: int

    # One pair of items. The low positions are X, D, r, p.
    @property
    def n(self):
        return self.d + 9 + self.a

    def name(self, address):
        z = address >> (self.a + 9)
        p = address % (1 << self.a)
        return (z << (self.a - self.j)) | (p >> self.j)

    def at(self, address):
        bits = address >> (self.a + 4)
        if bits & 31 & (16 | self.mask) != self.mask:
            return 0
        x = address % (1 << self.j)
        z = label(self.name(address), x, self.j)
        return self.seed >> ((x << self.j) | z) & 1

    def pieces(self):
        active = [(1 << (self.a + 8), 0)]
        active.extend((1 << (self.a + 4 + i), 1)
                      for i in range(4) if self.mask >> i & 1)
        for m, b in active:
            yield [(m, 1 - b)], 0
        for x in range(1 << self.j):
            columns = [label(self.name(1 << i), x, self.j) for i in range(self.n)]
            tests = [sum((v >> h & 1) << i for i, v in enumerate(columns))
                     for h in range(self.j)]
            for z in range(1 << self.j):
                eq = [(m, z >> h & 1) for h, m in enumerate(tests)]
                bit = self.seed >> ((x << self.j) | z) & 1
                yield active + fixed(0, self.j, x) + eq, bit


def differ(left, right, lo, hi):
    width = max(left.n, right.n)
    conflicts = [a + b for a, v in left.pieces()
                 for b, w in right.pieces() if v != w]
    return any(consistent(prefix + conflict)
               for prefix in intervals(lo, hi, width) for conflict in conflicts)


def replay():
    rng = Random(307)
    models = [
        Model(3, 2, 1, 3, 10), Model(4, 2, 1, 3, 10),
        Model(4, 2, 1, 12, 13), Model(3, 4, 2, 3, 38127),
        Model(4, 4, 2, 12, 33054), Model(4, 4, 2, 3, 38126),
    ]
    results = Counter()
    for m, n in product(models, repeat=2):
        size = 1 << (min(m.n, n.n) - 1)
        mismatches = [0]
        for a in range(size):
            mismatches.append(mismatches[-1] + (m.at(a) != n.at(a)))
        for length in (1, 16, 128, 1024, size):
            for _ in range(3):
                lo = rng.randrange(size - length + 1)
                hi = lo + length
                result = differ(m, n, lo, hi)
                assert result == (mismatches[hi] != mismatches[lo])
                results[result] += 1
    assert results[False] and results[True]
    return results[False], results[True]


def parameters(n, denom):
    # Exact floors, mu=1/denom, epsilon=1/4.
    L = n // denom
    lo, hi = 1 << L, 2 << L
    while lo + 1 < hi:
        v = (lo + hi) // 2
        if v ** denom <= 1 << n:
            lo = v
        else:
            hi = v
    B = lo * L
    P = 1 << (3 * B // 4 - 1).bit_length()
    q2 = 1 << (2 * (((B // 32).bit_length() - 1) // 2))
    return (32 << (4 * (L // 16))) * P, P, q2


def lengths():
    pairs = 0
    for denom in (9, 16):
        widths = [parameters(n, denom) for n in range(300, 701)]
        for i, (W, P, b) in enumerate(widths):
            assert P % b == 0
            for V, Q, c in widths[i + 1:]:
                if 3 * V >= 16 * W:
                    continue  # incompatible first-one ranges
                assert W <= V <= 4 * W and Q <= 4 * P
                assert 8 * c < Q and 2 * c < 2 * P
                assert 8 * W < 1 << (299 + i)
                assert W + (1 << (299 + i)) < 1 << (300 + i)
                pairs += 1
    # Holding X active and F=0, the four D pairs give separate forced runs.
    p = 64
    block = [i >> 7 & 1 for i in range(16 * p)]
    assert sum(block) == 8 * p
    assert max(map(len, ''.join(map(str, block)).split('0'))) == 2 * p
    return pairs


def masks():
    count = 0
    for k in range(1, 5):
        for choice in product((3, 12), repeat=k):
            mask = sum(v << (4 * i) for i, v in enumerate(choice))
            active = [x for x in range(1 << (4 * k)) if x & mask == mask]
            J = len(active) * 16
            assert J * J == 8 * (32 << (4 * k))
            assert active[0] == mask
            assert 3 * (1 << (4 * k)) <= 16 * mask
            count += 1
    return count


def adjustment():
    # Direct truth vectors. Index is free Z followed by p and then r1,r2.
    # Try every possible last point of the subset and all intermediate gates.
    f, a = 7, 2
    npoints = 1 << (f + a)
    split = npoints - (32 << a)
    table = (1 << (4 * npoints)) - 1
    early = (1 << (4 * split)) - 1
    columns = [sum(1 << i for i in range(4 * npoints) if i >> h & 1)
               for h in range(f + a + 2)]
    r2, r1 = columns[:2]
    allowed = {r1 & early}
    mask = table
    for h in range(f - 5 + 1):
        allowed.add((r1 | (r2 & mask)) & early)
        mask &= columns[-1 - h]

    # Composition proceeds by substituting into every occurrence of that wire.
    def plug(values, wire):
        at0 = values & (table ^ r2)
        at1 = values & r2
        return ((at0 | (at0 << 1)) & ~wire) | ((at1 | (at1 >> 1)) & wire)

    done = r1
    steps = 0
    for point in range(split, npoints):
        values = done | r2
        wires = []
        for h in reversed(range(f + a)):
            bit = columns[h + 2]
            if point >> h & 1:
                wires.append(r2 & bit)
            else:
                wires.extend((table ^ r2, r2 | bit, table ^ r2))
        for wire in [r2] + wires + [table]:
            values = plug(values, wire)
            assert (values & early) in allowed and (values & r1) == r1
            steps += 1
        assert values == done | (15 << (4 * point))
        done = values
    return steps


def queries():
    # P_0=4, so a sweep inspects 64 bits, represented here by one integer.
    live = (int("e" * 16, 16), (1 << 64) - 1)

    def check(blocks, selected):
        first = None
        for x, block in enumerate(blocks):
            if first is None:
                if not block:
                    continue
                first = x
                if first & selected != first or (first ^ (first >> 1)) & 0x555:
                    return False
                pattern = live[block >> 60 & 1]
            if block != (pattern if x & first == first else 0):
                return False
        return first is not None

    cases = accepted = flips = 0
    for k in (1, 2, 3):
        for choice in product((3, 12), repeat=k):
            A = sum(v << (4 * i) for i, v in enumerate(choice))
            for items in product((0, 3, 12, 15), repeat=k):
                T = sum(v << (4 * i) for i, v in enumerate(items))
                for pattern in live:
                    blocks = [pattern if x & T == T else 0
                              for x in range(1 << (4 * k))]
                    ok = check(blocks, A)
                    assert ok == (T & A == T)
                    cases += 1
                    accepted += ok
                    if k == 1:
                        for x in range(len(blocks)):
                            for j in range(64):
                                blocks[x] ^= 1 << j
                                assert not check(blocks, A)
                                blocks[x] ^= 1 << j
                                flips += 1
    return cases, accepted, flips


if __name__ == "__main__":
    print("translated counts, strict unions", grid())
    print("linear names, clipped triples", projections())
    print("batches", batches())
    print("intervals equal, different", replay())
    print("compatible length pairs", lengths())
    print("selection masks", masks())
    print("adjustment intermediates including endpoints", adjustment())
    print("query blocks tested, accepted, single flips", queries())
