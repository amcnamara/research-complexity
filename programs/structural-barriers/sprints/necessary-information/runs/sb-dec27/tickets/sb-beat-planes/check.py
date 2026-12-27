"""Exact inequalities and a small literal protocol. Run python3 -B check.py."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


d, p, t, b = map(Q, ("0.55199", "0.05822", "0.40017", "0.16645"))
e = Q(1, 6)
s = 1-e


def logs(x):
    """Enclose ln(x) by integrating the geometric series through power 22."""
    assert x >= 1
    z = (x-1)/(x+1)
    lo = 2*sum(z**j/j for j in range(1, 24, 2))
    return lo, lo + 2*z**25/(25*(1-z*z))


def bounds():
    lo, hi = logs(Q(2))
    low = logs(1/d)[0]/hi
    high = logs(1/d)[1]/lo
    save = logs(1+e)[0]/hi
    assert Q(6, 7) < Q(".857285") < low < high < Q(".857287")
    assert save > Q(".222392")
    assert 64*d**7 < 1 and d < s**3 and d*(1+e) < 1 and d*s + d*e == d
    c = 3*p*p/4
    a = 3*p - 3*p*p + c
    assert (a, c) == (Q(".1670334711"), Q(".0025421763"))
    private_a = (1+a)*high - c*save
    private_b = (1+b)*high
    assert private_a < Q(".999917") and private_b < Q(".999982")
    assert (1+a)*low > 1 and (1+b)*low < 1
    vert, horiz = 1-t*(1-a), 1-Q(2, 3)*(1-t)*(1-b)
    assert min(vert, horiz) > Q(2, 3)+Q(".000005")
    assert s*(1+e) < 1  # omitting a strip in the residual cost loses the saving
    print("private upper bounds (display rounded):", float(private_a), float(private_b))
    print("coverage margins (display rounded):", float(vert-Q(2, 3)), float(horiz-Q(2, 3)))


def labels(x, y, order):
    return ((y-x) % order, (-2*(y-2*x)) % order, (y-3*x) % order)


def geometry():
    for order in (5, 7, 11, 37, 71, 101, 163, 239):
        m = int(p*order/2)
        w = 2*m+1
        points = list(product(range(order), repeat=2))
        triples = [labels(x, y, order) for x, y in points]
        assert all(sum(row) % order == 0 for row in triples)
        for j in (0, 1, 2):
            assert {(a[j-1], a[j]) for a in triples} == set(points)
        counts = Counter(sum(min(r, order-r) <= m for r in row) for row in triples)
        assert counts[3] == 3*m*m + 3*m + 1
        assert order**2 - counts[0] == 3*w*order - 3*w*w + counts[3]
        assert sum(k*n for k, n in counts.items()) == 3*w*order
        assert all(0 < d/s**k < 1 and s**k*(d/s**k) == d for k in counts)
    print("geometry and exclusion cancellation: 8 primes")


def repetition():
    # A letter repeated at several rows must meet the most restrictive
    # demand there. Test the actual nested base and extension events.
    n = 0
    for word in product(range(3), repeat=5):
        for core in product((False, True), repeat=5):
            by_letter = prod(d*(1+e) if all(core[j] for j, x in enumerate(word) if x == i)
                             else d for i in set(word))
            assert by_letter >= d**5 * (1+e)**sum(core)
            assert s**len(set(word)) >= s**5
            for k in (1, 2, 3):
                assert (d/s**k)**len(set(word)) >= (d/s**k)**5
            n += 1
    print("repetitions and core placements:", n)


# A finite control on 125 rows. The dictionaries and cap are sized
# for a small field. The asymptotic prices are checked separately.
D, H = 5, 125
Z = range(D)
V = list(product(Z, repeat=2))
ABC = (0, 1, 2)
ALPHABET = frozenset(range(H))
POINTS = tuple(product(Z, repeat=3))
LAYERS = [frozenset(i for i, (_, _, w) in enumerate(POINTS) if w == z) for z in Z]
VERT = {v: frozenset(i for i, u in enumerate(POINTS) if u[:2] == v) for v in V}
PLANES = {(j, r): frozenset(i for i, (x, y, _) in enumerate(POINTS)
                            if labels(x, y, D)[j] == r) for j in ABC for r in Z}
LINES = [plane & layer for plane in PLANES.values() for layer in LAYERS] + list(VERT.values())
REQUESTS = LINES + [frozenset([i]) for i in range(H)]
BASE_DROP = [frozenset((2*i, 2*i+1)) for i in range(26)]
STRIP_DROP = [frozenset((52+2*i, 53+2*i)) for i in range(26)]
VERT_DROP = [frozenset([104+i]) for i in range(6)]


def choose(drops, rows, word):
    need = {word[i] for i in rows}
    return next(i for i, drop in enumerate(drops) if not need & drop)


def pack(index, width):
    assert 0 <= index < 2**width
    return format(index, f"0{width}b")


class ChoiceA:
    def __init__(self, shift):
        self.shift = shift
        self.active = {v: tuple(j for j in ABC if labels(*v, D)[j] == shift[j]) for v in V}
        self.core = frozenset(i for v in V if len(self.active[v]) == 3 for i in VERT[v])
        self.owner = [[v for v in V if self.active[v] and self.active[v][0] == j] for j in ABC]
        lengths = [5]*D + [5+3*len(vs) for vs in self.owner]
        self.fields = [slice(sum(lengths[:i]), sum(lengths[:i+1])) for i in range(len(lengths))]
        assert sum(lengths) == 79 and len(self.core) == D

    def supply(self, word):
        fields = [pack(choose(BASE_DROP, layer-self.core, word), 5) for layer in LAYERS]
        for j in ABC:
            head = pack(choose(STRIP_DROP, PLANES[j, self.shift[j]], word), 5)
            tail = "".join(pack(choose(VERT_DROP, VERT[v], word), 3) for v in self.owner[j])
            fields.append(head+tail)
        return "".join(fields).ljust(H, "0")

    def observe(self, msg, req):
        x, y, z = POINTS[min(req)]
        v = (x, y)
        if req == VERT[v]:
            active = self.active[v]
            if not active:
                return None, 0, False
            fields = [msg[self.fields[D+j]] for j in active]
            allowed = ALPHABET
            for f in fields:
                allowed -= STRIP_DROP[int(f[:5], 2)]
            start = 5+3*self.owner[active[0]].index(v)
            residual = VERT_DROP[int(fields[0][start:start+3], 2)]
            return allowed-residual, len(fields), False
        j = 0 if len(req) == 1 else next(j for j in ABC if req <= PLANES[j, labels(x, y, D)[j]])
        layer = msg[self.fields[z]]
        extension = BASE_DROP[int(layer, 2)]
        base = ALPHABET - extension
        if j not in self.active[v]:
            return base, 1, False
        strip = msg[self.fields[D+j]]
        excluded = STRIP_DROP[int(strip[:5], 2)]
        return (base-excluded) | extension, 2, extension


class ChoiceB:
    def __init__(self, j, z):
        self.blocks = [PLANES[j, r] for r in Z] + [LAYERS[z]]

    def supply(self, word):
        return "".join(pack(choose(BASE_DROP, block, word), 5)
                       for block in self.blocks).ljust(H, "0")

    def observe(self, msg, req):
        for i, block in enumerate(self.blocks):
            if req <= block:
                return ALPHABET - BASE_DROP[int(msg[5*i:5*i+5], 2)], 1, False
        return None, 0, False


def report(keep, table):
    if keep is None:
        return 0
    assert len(keep) <= H-1
    filled = table & sum(1 << i for i in keep)
    if filled.bit_count() % 2:
        filled |= 1 << min(ALPHABET-keep)
    return filled & ((1 << (H-1))-1)


def reader(name, letters):
    assert 0 <= name < 2**(H-1)
    table = name | ((name.bit_count() % 2) << (H-1))
    return tuple((table >> x) & 1 for x in letters)


def protocol():
    assert len(set(REQUESTS)) == 225
    words = [list(range(H)), [H-1]*H, [x for x, y, z in POINTS],
             [(3*x+2*y+z) % 2 for x, y, z in POINTS]]
    ones = 2**H-1
    tables = (0, ones, ones//3)
    draws = [(t/25, ChoiceA(labels(*v, D))) for v in V]
    draws += [((1-t)/15, ChoiceB(j, z)) for j, z in product(ABC, Z)]
    assert sum(w for w, _ in draws) == 1
    needed, tests = 0, 0
    access = Counter()
    for word in words:
        hits = Counter()
        for weight, draw in draws:
            msg = draw.supply(word)
            assert len(msg) == H
            for req in REQUESTS:
                letters = [word[i] for i in sorted(req)]
                keep, reads, extra = draw.observe(msg, req)
                access[reads] += 1
                if extra and set(letters) & extra:
                    needed += 1
                assert keep is None or set(letters) <= keep
                for table in tables:
                    got = reader(report(keep, table), letters)
                    truth = tuple((table >> i) & 1 for i in letters)
                    assert keep is None or got == truth
                    if got == truth:
                        hits[req, table] += weight
                    tests += 1
        for req in REQUESTS:
            target = 1 if len(req) == 1 else (
                1-t*Q(12, 25) if req in VERT.values() else t+(1-t)*Q(7, 15))
            assert hits[req, ones] == target >= Q(2, 3)
            assert all(hits[req, table] >= target for table in tables)
    assert needed > 0 and set(access) == set(range(4))
    print("protocol:", tests, "cases,", needed, "queries use the extension")
    print("field reads per word, draw and request:", dict(access))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    bounds()
    geometry()
    repetition()
    protocol()
