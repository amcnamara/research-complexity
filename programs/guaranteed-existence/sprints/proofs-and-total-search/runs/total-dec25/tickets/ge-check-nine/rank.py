"""Independent finite checks via fixed Hamming weights and matching ranks.

The value at each rank is an ordinary average. Apply a linear combination
of forward differences afterwards. No signed inclusion-moment table is read.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, lcm, perm, prod


def lagrange(n, k, z):
    return prod(F(z-j, k-j) for j in range(n+1) if j != k)


def newton(values, a, b, h):
    out = 0
    factor = F(1)
    for j in range(len(values)):
        out += factor * values[0]
        values = [y-x for x, y in zip(values, values[1:])]
        if values:
            factor *= F((a-j)*(b-j), (j+1)*(h-j))
    return out


def rank_weights(a, b, h, depth):
    end = min(a, b, depth+1)
    return [newton([int(t == i) for t in range(end+1)], a, b, h)
            for i in range(end+1)]


def check_unmatched():
    # Favour neither side. a is always the active port count on the side
    # carrying the marked, still unused port. Include exhausted opposite lists.
    count = 0
    for d in range(1, 6):
        for a, b in product(range(1, 10), range(10)):
            end = min(a, b, d+1)
            for h in (F(d+1), F(2*d+1, 2), F(2**d + 3)):
                w = rank_weights(a, b, h, d)
                assert sum(w) == 1
                for s in range(min(a-1, b, d)+1):
                    # Probability of a particular s-matching with this
                    # extra port unused, by directly counting completions.
                    prob = []
                    for t in range(end+1):
                        ways = comb(a, t)*perm(b, t)
                        good = (comb(a-1-s, t-s)*perm(b-s, t-s) if t >= s else 0)
                        prob.append(F(good, ways))
                    expected = (h-b) / prod(h-j for j in range(s+1))
                    assert sum(v*p for v, p in zip(w, prob)) == expected
                    count += 1
    return count


def raw_words(n, copies, z, b, depth):
    """Yield ordinary Boolean assignments grouped by equal signed weight."""
    h = z * copies
    a = n * copies
    for k in range(n+1):
        slice_weight = lagrange(n, k, z) / comb(n, k)
        for t, val in enumerate(rank_weights(copies*k, b, h, depth)):
            atom = slice_weight * val / (comb(k*copies, t)*perm(b, t))
            if not atom:
                continue

            def generate(k=k, t=t):
                for indices in combinations(range(n), k):
                    mask = sum(1 << j for j in indices)
                    active = [j for j in range(a) if j % n in indices]
                    for ports in combinations(active, t):
                        for mates in permutations(range(b), t):
                            word = mask
                            for u, v in zip(ports, mates):
                                # Cut prefix lengths are the zero-based
                                # positions of the actual partners.
                                word |= ((1 << v)-1) << (n + u*(b-1))
                                word |= ((1 << u)-1) << (n + a*(b-1) + v*(a-1))
                            yield word
            yield atom, generate()


def transpose(words, size):
    """Return a bit set of the atoms having each raw variable equal to one."""
    columns = [bytearray((len(words)+7)//8) for _ in range(size)]
    for t, word in enumerate(words):
        while word:
            low = word & -word
            columns[low.bit_length()-1][t//8] |= 1 << (t % 8)
            word ^= low
    return [int.from_bytes(col, "little") for col in columns]


def audit(copies, z, b):
    n, depth = 5, 4
    a = n*copies
    size = n + a*(b-1) + b*(a-1)
    grouped = defaultdict(list)
    for wt, atoms in raw_words(n, copies, z, b, depth):
        grouped[wt].extend(atoms)
    words = [x for group in grouped.values() for x in group]
    den = lcm(*(w.denominator for w in grouped))
    parts = []
    offset = 0
    for w, group in grouped.items():
        parts.append((int(w*den), ((1 << len(group))-1) << offset))
        offset += len(group)
    universe = (1 << len(words))-1
    data = transpose(words, size)
    left = [[i % n, *range(n+i*(b-1), n+(i+1)*(b-1)), "zero"] for i in range(a)]
    base = n+a*(b-1)
    right = [["one", *range(base+j*(a-1), base+(j+1)*(a-1)), "zero"] for j in range(b)]
    cols = dict(enumerate(data)) | {"one": universe, "zero": 0}
    for cut in left+right:
        assert all((cols[x] & cols[y]) == cols[y] for x, y in zip(cut, cut[1:]))

    def measure(mask):
        return sum(w*(chunk & mask).bit_count() for w, chunk in parts)

    assert measure(universe) == den
    delta = copies*z-b
    net = 0
    sources = tests = maximum = 0
    for i, j in product(range(a), range(b)):
        slots = left[i][j:j+2] + right[j][i:i+2]
        variables = sorted({x for x in slots if isinstance(x, int)})
        spare = [x for x in range(size) if x not in variables]
        for pattern in product(range(2), repeat=len(variables)):
            assignment = dict(zip(variables, pattern)) | {"one": 1, "zero": 0}
            u, v, p, q = (assignment[x] for x in slots)
            diff = (u > v) - (p > q)
            if not diff:
                continue
            hit = universe
            for x in variables:
                hit &= cols[x] if assignment[x] else universe ^ cols[x]
            if not hit:
                continue
            sources += 1
            net += diff*measure(hit)
            for length in range(depth-len(variables)+1):
                for extra in combinations(spare, length):
                    for bits in product(range(2), repeat=length):
                        selected = hit
                        for x, bit in zip(extra, bits):
                            selected &= data[x] if bit else universe ^ data[x]
                        value = measure(selected)
                        assert delta or value == 0
                        maximum = max(maximum, abs(value))
                        tests += 1
    assert F(net, den) == delta and sources and tests
    # Adverse test beyond the degree hypothesis. Conditioning the balance
    # identity on all n distinct activities being one detects the endpoint.
    full = universe
    for idx in range(n):
        full &= data[idx]
    outside = F((a-b)*measure(full), den)
    assert outside == (a-b)*lagrange(n, n, z)
    if not delta:
        assert outside != 0
    return len(words), sources, tests, F(maximum, den), F(net, den), outside


if __name__ == "__main__":
    print("unmatched counts", check_unmatched())
    print("atoms, live sources, refinements, peak, net, full-slice test")
    for case in ((2, F(5, 2), 5), (1, F(6), 6), (1, F(41, 8), 5)):
        print(*audit(*case))
