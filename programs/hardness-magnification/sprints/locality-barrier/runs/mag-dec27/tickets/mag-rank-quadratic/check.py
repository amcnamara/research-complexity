"""Finite structural checks for quadratic.md. No MCSP labels are computed."""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def bit(a, i):
    return (a >> i) & 1


def run_expansion(n, k, mask):
    """Return the output disagreement table, weighted XOR slack and gate count."""
    if not n or not k:
        return (((1 << (1 << n))-1) if 0 in mask else 0), 0, 0
    top = 1 << (n-1)
    a, sa, ca = run_expansion(n-1, k, [v for v in mask if not v & top])
    b, sb, cb = run_expansion(n-1, k-1, [v-top for v in mask if v & top])
    return a | ((a ^ b) << top), 2*sa+sb+2*(a & b).bit_count(), ca+cb+top


def expansion_test():
    total = 0
    for n in range(1, 6):
        size = 1 << n
        supports = [v for v in range(size) if 1 <= v.bit_count() <= 2]
        truth = {v: sum(int(z & v == v) << z for z in range(size)) for v in supports}
        for bits in product((0, 1), repeat=len(supports)):
            active = [v for b, v in zip(bits, supports) if b]
            table, slack, gates = run_expansion(n, 2, active)
            direct = price = 0
            for v in active:
                direct ^= truth[v]
                price += size >> v.bit_count()
            assert direct == table and gates <= 2*size
            assert price == slack+table.bit_count() and slack >= 0
            total += 1
    print(total, "mixed linear and quadratic coefficient differences")


def deep_path():
    n, d = 80, 16
    assert d == n//5 and d <= n*n//8
    # The first d address bits are ANDed in order.
    count = [0]*(d+1)
    for z in range(1 << d):
        depth = next((i+1 for i in range(d) if not bit(z, i)), d)
        count[depth] += 1
    moment = sum(c*comb(j, 2) for j, c in enumerate(count))
    for j in range(1, d+1):
        assert sum(count[j:]) << j <= (d+1)*(1 << d)
    # Exactly four prefixes give a nonzero mixed difference for each tested pair.
    ones = (1 << d)-1
    bad = 0
    for i, j in combinations(range(d), 2):
        face = [ones ^ (a << i) ^ (b << j) for a, b in product(range(2), repeat=2)]
        assert len(set(face)) == 4 and sum(z == ones for z in face) == 1
        bad += len(face)
    assert bad == 4*comb(d, 2) <= 4*moment
    # Even disjoint faces can all hit the spike if their prefixes are biased.
    assert (1 << (n-d)) >= (1 << n)//n**6
    print("depth", d, "bad mass", Fraction(bad, 1 << d),
          "bound", Fraction(4*moment, 1 << d))


def disjoint_test():
    rng = Random(2744)
    n, m = 16, 31
    size = 1 << n
    pairs = list(combinations(range(n), 2))
    used, trials = set(), []
    for i, j in pairs + [(i, None) for i in range(n)]:
        sample = []
        while len(sample) < m:
            z, w = rng.randrange(size), rng.randrange(size)
            starts = (z, z ^ (1 << j)) if j is not None else (z, w, z ^ w)
            points = tuple(z0 ^ (b << i) for z0 in starts for b in (0, 1))
            if len(set(points)) == len(points) and not used.intersection(points):
                used.update(points)
                sample.append(points)
        trials.append(sample)
    assert len(used) == m*(4*len(pairs)+6*n)

    def votes(table):
        return [[sum(table[z] for z in tr) % 2 for tr in block] for block in trials]

    def difference(a, b):
        return sum(x != y for x, y in zip(a, b))

    # A full matching still meets columns with nearly every coefficient changed.
    matching = [int(i % 2 == 0 and j == i+1) for i, j in pairs]+[0]*n
    match_table = [((z & (z >> 1) & 0x5555).bit_count() & 1) for z in range(size)]
    assert all(all(v == b for v in vs) for vs, b in zip(votes(match_table), matching))
    forced = [0]*size
    for block in trials:
        for tr in block:
            forced[tr[0]] = 1
    assert all(all(v) for v in votes(forced))
    assert difference(matching, [1]*len(trials)) == n*n//2

    # Dense example plus a tree computing another two-bit product.
    q = [int((i+2*j) % 3 != 1) for i, j in pairs]
    a = [int(i % 3 == 1) for i in range(n)]
    adj = [sum((q[p] << j) for p, (k, j) in enumerate(pairs) if k == i) for i in range(n)]
    lin = sum(b << i for i, b in enumerate(a))
    clean = [((z & lin).bit_count() + sum((z & adj[i]).bit_count()
             for i in range(n) if bit(z, i))) % 2 for z in range(size)]
    y = [rng.getrandbits(1) for _ in range(size)]
    x = [v ^ int(z & 3 == 3) for z, v in enumerate(clean)]
    expected = q + a
    expected[0] ^= 1
    assert all(all(v == b for v in vs) for vs, b in zip(votes(x), expected))
    # A wrong quadratic estimate at (0,1) would tie two ordinary derivatives.
    for i in range(n):
        flips = sum((x[z] ^ clean[z]) != (x[z ^ (1 << i)] ^ clean[z ^ (1 << i)])
                    for z in range(size))
        assert flips == (size//2 if i in (0, 1) else 0)
    edit_count = n*(n.bit_length()-1)//8
    for tr in trials[0][:edit_count]:
        x[tr[0]] ^= 1
    vx, vy = votes(x), votes(y)
    assert sum(difference(v, [b]*m) for v, b in zip(vx, expected)) == edit_count
    assert [int(sum(v)*2 >= m) for v in vx] == expected
    # Telescope the unmatched bits, trial XOR trees and two orientation cuts.
    H = difference(x, y)
    left = sum(x[z] != y[z] for z in range(size) if z not in used)
    D = 0
    for block, u, v in zip(trials, vx, vy):
        for trial in block:
            acc = 0
            for z in trial:
                e = x[z] ^ y[z]
                left += 2*(e & acc)
                acc ^= e
        high, low = (u, v) if sum(u) >= sum(v) else (v, u)
        if sum(high) > m//2 >= sum(low):
            D += 1
            left += sum(high)-m//2-1 + m//2-sum(low)
            left += 2*sum((1-b)*c for b, c in zip(high, low))
        else:
            left += difference(u, v)
    assert left == H-D
    print(len(used), "distinct sampled addresses,", edit_count,
          "damaged votes, one confident quadratic error")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions require normal Python mode.")
    expansion_test()
    deep_path()
    disjoint_test()
