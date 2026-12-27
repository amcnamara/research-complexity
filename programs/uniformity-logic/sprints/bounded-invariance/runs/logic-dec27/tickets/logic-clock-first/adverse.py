"""Finite adverse cases for the two-endpoint and scale arguments."""
from itertools import product
from math import isqrt


def paths(row):
    """Two initial-choice tests. A path makes two adaptive bit probes."""
    hit, reads = [], set()
    for side in (0, 1):
        when = None
        for j in range(4):
            a = 2*j
            b = (a + 1 + 2*row[a]) % len(row)
            if (row[a] ^ row[b]) == side:
                when = 3+j
                reads.update([a, b])
                break
        hit.append(when)
    return hit, reads


def switches():
    all_rows = list(product((0, 1), repeat=8))
    even = [x for x in all_rows if sum(x) % 2 == 0]
    odd = [x for x in all_rows if sum(x) % 2]
    trials = changed = new_only = old_only = 0
    total_reads = 0
    for r in range(8):
        converted = []
        for x in even:
            y = x[:r] + (1-x[r],) + x[r+1:]
            converted.append(y)
            hx, left = paths(x)
            hy, right = paths(y)
            total_reads += (r in left)+(r in right)
            if hx != hy:
                changed += 1
                assert r in left or r in right
                new_only += r not in left
                old_only += r not in right
            trials += 1
        assert sorted(converted) == odd
    assert new_only > 0 and old_only > 0
    assert changed <= total_reads <= 2*len(even)*4
    return trials, changed, old_only, new_only


def triangular():
    # Level 0 is the low bit. Check all Boolean tables on three levels.
    def f(table, v):
        return (table >> v) & 1

    choices = []
    admitted = []
    for a in range(3):
        ok = []
        for table in range(256):
            good = all(f(table, v) == f(table, v+(1 << k))
                       for k in range(a, 3) for v in range(1 << k))
            earlier_only = all(f(table, v) == f(table, v % (1 << a))
                               for v in range(8))
            assert good == earlier_only
            if good:
                ok.append(table)
        choices.append(len(ok))
        admitted.append(ok)
    solved = 0
    for tables in product(*admitted):
        v = 0
        for a, table in enumerate(tables):
            v |= f(table, v) << a
        fixed = [x for x in range(8)
                 if all(f(table, x) == (x >> a) & 1 for a, table in enumerate(tables))]
        assert fixed == [v]
        solved += 1
    # Testing only from the all-zero pattern misses this dependency.
    assert all(not (x & 2 and x & 4) for x in (0, 1, 2, 4))
    assert (6 & 2 and 6 & 4)
    return choices, solved


def certify():
    # Run the parity verifier on a reduced address format. A malformed
    # width gets zero replies even when the label has a correct prefix.
    level, key_width, row_width, true_width = 2, 3, 2, 4
    label, key = "1011", "011"
    def address(z, y, r):
        return "1"*(level+1) + "0" + z + y + r

    oracle = set()
    for iz in range(1 << true_width):
        for iy in range(1 << key_width):
            for ir in (0, 3):
                oracle.add(address(f"{iz:04b}", f"{iy:03b}", f"{ir:02b}"))
    flipped = address(label, key, "01")
    oracle.add(flipped)
    hits = []
    pairs = 0
    for w in range(1, true_width+2):
        for iz in range(1 << w):
            for iy in range(1 << key_width):
                z, y = format(iz, f"0{w}b"), f"{iy:03b}"
                parity = 0
                for ir in range(1 << row_width):
                    parity ^= address(z, y, f"{ir:02b}") in oracle
                if parity:
                    hits.append((z, y))
                pairs += 1
    assert hits == [(label, key)]
    return pairs, len(hits)


def valuation(x):
    return (x & -x).bit_length()-1


def levels():
    # Check the assignment and all first times through a finite binary size.
    tests = 0
    for e in range(5):
        assigned = [2**u for u in range(6, 140) if valuation(u+1) == e]
        assert all(y == x * 2**(2**(e+1)) for x, y in zip(assigned, assigned[1:]))
        bound = max(assigned[0], 2**(2**(e+1)))
        for j in list(range(1, 258)) + [1023, 1024, 1025, 8191, 8192, 8193]:
            eligible = [ell for p, ell in zip([0]+assigned, assigned) if p < j <= ell]
            assert len(eligible) == 1
            ell = eligible[0]
            assert ell <= bound*j
            for g in (0, isqrt(ell), ell):
                low = max(0, j-g-1)
                for n in (1 << (j-1), (1 << j)-1):
                    q = ((n >> low) << low)-1
                    t = n-1
                    assert (q+1).bit_length() == j
                    assert 0 <= t-q <= n >> min(g, j)
                    assert t <= 2*q
                    if g == 0 and n == (1 << j)-1:
                        assert t-q == (1 << (j-1))-1
                    tests += 1
    return tests


def width(ell, g):
    return 2 + (ell.bit_length()-1) + g(ell)


def stages(g):
    prev = 0
    samples = []
    for s in range(1, 11):
        d = 2**s
        k = 64
        while True:
            total = sum(width(k << i, g) for i in range(s+1))
            if k > prev and k >= 8*d and total*d <= k:
                break
            k *= 2
        assert k.bit_length() < 256
        assert 2*((8+d)*k+1) <= k*k
        assert ((d*k+1)**2).bit_length() <= k
        # The trial sublist starts at 2^k. Work in exponents.
        loss = k//d
        assert (loss+1) + (k-loss-1) == k and k-loss-2 > 0
        assert total <= loss < loss+1
        samples.append((s, k, total, loss, k-loss-2))
        prev = d*k
    return samples


def collisions():
    # Four views on eight potential first times. Compare all assignments.
    # Horizons half a stride after the current time stay inside its interval.
    count = 0
    for v in product(range(4), repeat=8):
        i, j = next((i, j) for j in range(1, 8) for i in range(j) if v[i] == v[j])
        t, later = 65+8*i, 65+8*j
        n = t+4
        assert n-t >= 4 and later-n >= 4
        for answer in (False, True):
            chosen = later if answer else t
            assert (chosen <= n) != answer
        count += 1
    return count


if __name__ == "__main__":
    print("couplings, differences, old only, new only", switches())
    print("three levels, fixed points", triangular())
    print("pairs over all widths, odd pairs", certify())
    print("assignment and truncation tests", levels())
    for g in (lambda _: 0, isqrt):
        z = stages(g)
        print("first and last stage (s, k, width, k/d, separation exponent)", z[0], z[-1])
    print("collision tables", collisions())
