"""Exact finite checks. Policies may choose a different test at each prefix."""
from functools import cache
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial


def subsets(bits):
    s = bits
    while True:
        yield s
        if not s:
            return
        s = (s-1) & bits


def union(words):
    u = 0
    for word in words:
        u |= word
    return u


@cache
def tables(n):
    return [(sum(1 << x for x in range(1 << n) if x & (1 << i))) for i in range(n)]


def optimize(w, base):
    """Maximize the mass of first disagreements at a specified level.

    Four variables, bias 1/base. Masks over the 16 words represent the
    common prefix region. Crossing out of a region is an earlier change.
    """
    n = 4
    all_rows = (1 << (1 << n))-1
    terms = [sum(1 << x for x in range(1 << n) if x & m == m)
             for m in range(1, 1 << n) if m.bit_count() <= w]
    dnfs = {0, all_rows}
    for t in terms:
        dnfs |= {a | t for a in dnfs}

    def dual(f):
        return sum(1 << i for i in range(1 << n) if not (f >> (15-i) & 1))

    tests = dnfs | {dual(f) for f in dnfs}
    pairs = [((1 << x) | (1 << (x | 1 << i)), (base-1)**(n-1-x.bit_count()))
             for i in range(n) for x in range(1 << n) if not x >> i & 1]

    @cache
    def best(region, level):
        if region.bit_count() < 2:
            return 0
        parts = {region & f for f in tests}
        if level == 1:
            internal = [(e, weight) for e, weight in pairs if e & region == e]
            return max(sum(t for e, t in internal if 0 < e & lo < e) for lo in parts)
        return max(best(lo, level-1)+best(region ^ lo, level-1) for lo in parts)

    nums = [best(all_rows, i) for i in range(1, 4)]
    den = base**(n-1)
    assert max(nums) <= base*w*den
    print("width, denominator of bias, tests, maxima numerators, common denominator",
          w, base, len(tests), nums, den)


class Gates:
    def __init__(self, one):
        self.one = one
        self.count = 0

    def meet(self, xs):
        val = self.one
        for x in xs:
            self.count += 1
            val &= x
        return val

    def join(self, xs):
        val = 0
        for x in xs:
            self.count += 1
            val |= x
        return val


def wire(g, x, invert, model):
    a, o = g.meet, g.join
    if model == 0:
        return o([a(x[:2]), x[2]])
    if model == 1:
        # The last guard depends on many earlier zero positions when
        # frozen, although only x[5] can first change here.
        zeros = [invert(bit) for bit in x[:5]]
        return invert(o([x[5]]+[a([b, c]) for b, c in zip(zeros, x)]))
    if model == 2:
        hi = invert(o(a(pair) for pair in combinations(x[:3], 2)))
        lo = invert(o([a(x[:3]), a([hi, o(x[:3])])]))
        return o([a([lo, x[3]]), a([hi, x[4]]), x[5]])
    if model == 3:
        left = invert(o([a(x[:2]), a(x[2:4])]))
        right = invert(a([o([left, x[0]]), o([left, x[5]]), x[4]]))
        last = invert(o([a([right, x[2]]), a([left, x[3]])]))
        return o([a([last, x[4]]), a([right, x[1]]), left])
    if model == 4:
        return invert(a([x[0], o(x[1:])]))
    # No binary source gates.
    return invert(invert(invert(x[3])))


def source(x, model):
    g = Gates((1 << 64)-1)
    bits = []

    def negate(value):
        bits.append(value)
        return value ^ g.one

    ans = wire(g, x, negate, model)
    return ans, bits, g.count


def support(bits, live):
    return sum(1 << i for i in range(6) if live >> i & 1 and
               any((b ^ (b >> (1 << i))) & ~tables(6)[i] for b in bits))


def replay_cut(x, model, t, j, bits, size):
    """One positive control at each formerly negative wire. One source copy."""
    if j > t.bit_count():
        return 0
    g = Gates((1 << 64)-1)
    mono = {s: g.meet(x[i] for i in range(6) if s >> i & 1)
            for s in subsets(t) if j <= s.bit_count() <= j+1}
    at = {s: u for s, u in mono.items() if s.bit_count() == j}
    low = g.join(at.values())
    high = g.join(u for s, u in mono.items() if s.bit_count() == j+1)
    controls = [g.join(u for s, u in at.items() if not (b >> s & 1)) for b in bits]
    start = g.count
    test = wire(g, x, lambda _: controls.pop(0), model)
    assert not controls and g.count-start == size
    return g.join([high, g.meet([low, test])])


def audit(model):
    edges = list(combinations(range(4), 2))
    variables = tables(6)
    one = (1 << 64)-1
    _, orig, _ = source(variables, model)
    tr = [tuple(b >> x & 1 for b in orig) for x in range(64)]
    order = sorted(range(64), key=int.bit_count)
    cert = [next(c for c in order if all(tr[y] == tr[x] or (x^y) & c for y in range(64)))
            for x in range(64)]
    k = max(c.bit_count() for c in cert)
    chain_check(tr, len(orig), model)
    live_words = {sum(1 << i for i, (a, b) in enumerate(edges) if v >> a & v >> b & 1)
                  for v in range(16)}
    count = probes = covers = detours = 0
    for live in live_words:
        outside = 63 ^ live
        for z in subsets(outside):
            x = [v if live >> i & 1 else one if z >> i & 1 else 0
                 for i, v in enumerate(variables)]
            y, bits, size = source(x, model)
            t = support(bits, live)
            for b in bits:
                assert all((b >> r & 1) == (b >> (r & t) & 1) for r in range(64))
            for j in range(11):
                cut = replay_cut(x, model, t, j, bits, size)
                expected = sum(1 << r for r in range(64)
                               if (r & t).bit_count()+(y >> r & 1) > j)
                assert cut == expected
                probes += 64
            count += 1
            for free in subsets(live):
                completed = z | free
                a = 0
                for depth in range(t.bit_count()):
                    options = union(cert[completed ^ b] for b in subsets(a))
                    assert options.bit_count() <= (1 << depth)*k
                    choices = options & live & ~a
                    # Prefer an irrelevant candidate when possible.
                    step = choices & ~t or choices
                    assert step
                    detours += int(bool(step & ~t))
                    a |= step & -step
                    assert a.bit_count() == depth+1
                    covers += 1
    return count, probes, covers, detours


def chain_check(tr, q, model):
    a, b = Fraction(1, 8), Fraction(1, 4)

    def cdf(j, p):
        return sum(comb(6, t)*p**t*(1-p)**(6-t) for t in range(j, 7))

    def moment(k):
        return sum((-1)**j*comb(5-k, j)*(b**(k+j+1)-a**(k+j+1))/(k+j+1)
                   for j in range(6-k))

    def first(x, i):
        u, v = tr[x], tr[x | (1 << i)]
        assert u <= v
        return next((l for l in range(q) if u[l] != v[l]), None)

    integrated = [Fraction(0)]*q
    for x in range(64):
        for i in range(6):
            l = first(x, i)
            if l is not None:
                integrated[l] += moment(x.bit_count())
    jump = [cdf(j, b)-cdf(j, a) for j in range(1, 7)]
    arrivals = [Fraction(0)]*q
    for perm in permutations(range(6)):
        seen, x = set(), 0
        for j, i in enumerate(perm):
            l = first(x, i)
            if l is not None:
                name = (l, tr[x][:l])
                assert name not in seen
                seen.add(name)
                arrivals[l] += jump[j]
            x |= 1 << i
    assert arrivals == [t*factorial(6) for t in integrated]
    assert all(t <= 2**l for l, t in enumerate(integrated))
    if model == 1:
        assert integrated == [b-a]*6


def labels():
    # Enumerate vertex labellings, without independent permutations of edges.
    edges = list(combinations(range(4), 2))
    maps = [[edges.index(tuple(sorted((p[i], p[j])))) for i, j in edges]
            for p in permutations(range(4))]
    for t in range(64):
        images = [sum(1 << p[i] for i in range(6) if t >> i & 1) for p in maps]
        for x in range(64):
            assert sum((x & s).bit_count() for s in images)*6 == (
                len(maps)*x.bit_count()*t.bit_count())
    print("support and word pairs under all vertex labellings", 64*64)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for width in (1, 2):
        for base in (4, 8):
            optimize(width, base)
    checks = [audit(i) for i in range(6)]
    print("chains", 6*factorial(6))
    print("restrictions, score rows, exposure steps, irrelevant choices",
          *map(sum, zip(*checks)))
    labels()
