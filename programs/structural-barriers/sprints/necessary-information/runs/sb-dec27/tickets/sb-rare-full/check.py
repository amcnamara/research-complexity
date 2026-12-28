"""Rational bounds, finite changes of measure and a small access replay."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

p, x, b, c, d = map(Q, ("0.0584", "0.40032", "0.16624", "0.0024", "0.55193"))
a = 3*p*(1-p) + c
g, s = Q(2, 9), Q(3, 4)
L, J, K = Q("0.85745"), Q(5, 12), Q(4, 15)  # upper bounds


def parameters():
    assert Q(3000, 3499) < Q("0.8574")
    assert 1 - 64*d**7 > Q("0.00145")
    assert 1/(64*d**7) - 1 < Q("0.00146")
    assert (6+Q("0.00145")/Q("0.694"))/7 > Q("0.8574")
    assert (6+Q("0.00146")/Q("0.693"))/7 < L
    assert Q(4, 3)**12 < 2**5 and Q(81, 56)**15 < 2**8
    assert d**3499 * 2**3000 < 1
    assert d < s*s and 3*p*p/4 > c
    assert x*(1-a) < Q(1, 3) and (1-x)*(1-b)*2/3 < Q(1, 3)
    assert x*c == Q("0.000960768") < Q(1, 1000)
    assert (1+a-2*c)*L+c*(K+5*J/2) == Q("0.999984205984") < 1
    assert (1+b)*L == Q("0.999992488") < 1

    # A fresh letter at a full row. Test the raw product comparison
    # without charging for the global set, independently of the code tests.
    mass = Counter()
    for common, layer, i, j, k in product(range(2), repeat=5):
        probs = (g, s*s, s, s, s)
        weight = Q(1)
        for bit, chance in zip((common, layer, i, j, k), probs):
            weight *= chance if bit else 1-chance
        flags = (common or (i and j and k), *(common or (layer and t) for t in (i,j,k)))
        mass[flags] += weight
    r = Q(317, 576)
    assert sum(mass.values()) == 1
    assert all(sum(w for events,w in mass.items() if events[i]) == r for i in range(4))
    joint = mass[(1, 1, 1, 1)]
    assert joint == Q(3749, 9216) and joint**3 > r**5
    assert r + (1-r)/400 < d
    print(f"strict budgets and rate, full-row joint {joint} vs marginal {r}")


def tilt():
    """Six full positions and five letters. Use unit finite tolerances.
    Test all global sets. Off the full letters check every subset pattern.
    """
    blocks = [(0,1,2), (3,4,5), (0,2,4), (1,3,5), (1,2,3,4), tuple(range(6))]
    alphabet = set(range(5))
    choices = [set(i for i in alphabet if mask >> i & 1) for mask in range(32)]
    cases = 0
    for word in product(range(4), repeat=6):
        full = set(word)
        outside = alphabet - full
        m = len(full)
        tests = [({word[i] for i in group}, len(group)) for group in blocks]
        weights = Counter()
        fresh = Q(0)
        for common in choices:
            cases += 1
            k = len(common & full)
            if 2*k > m+2 or any(2*len(letters-common) > rows+2 for letters,rows in tests):
                continue
            original = g**len(common) * (1-g)**(5-len(common))
            tail = frozenset(common & outside)
            modified = Q(1, 2**m) * g**len(tail) * (1-g)**(len(outside)-len(tail))
            assert (modified/original)**2 == Q(81,56)**m * Q(7,2)**(2*k-m)
            assert modified**2 <= Q(81,56)**m * 16 * original**2
            fresh += modified
            weights[tail] += original
        accepted = sum(weights.values())
        assert fresh >= Q(1,2) and Q(81,56)**m * 16 * accepted**2 >= Q(1,4)
        assert len(weights) == 2**len(outside)
        for tail, prob in weights.items():
            assert prob/accepted == g**len(tail) * (1-g)**(len(outside)-len(tail))
    print(f"{cases} word/set pairs, likelihood and conditional law")


def offsets(v, D):
    i, j = v
    return ((j-i) % D, (-2*(j-2*i)) % D, (j-3*i) % D)


def triples(M, shift):
    """Count sums of two integers in [-M,M] in the shifted third interval."""
    def below(z):
        if z < -2*M:
            return 0
        if z > 2*M:
            return (2*M+1)**2
        if z >= 0:
            return (2*M+1)**2 - below(-1-z)
        n = z+2*M+1
        return n*(n+1)//2
    return below(shift+M) - below(shift-M-1)


def levels(D, M, shift):
    n = 2*M+1
    three = triples(M, shift)
    two = 3*n*n-3*three
    one = 3*n*D-2*two-3*three
    return [D*D-three-two-one, one, two, three]


def geometry():
    count = 0
    for D in (5, 13, 17, 31, 43, 61, 83, 103):
        labels = [offsets(v, D) for v in product(range(D), repeat=2)]
        assert all(sum(w) % D == 0 for w in labels)
        for M in range((D-2)//6+1):
            initial = {i % D for i in range(-M,M+1)}
            previous = 3*M*M+3*M+1
            for shift in range(3*M+2):
                hits = [0]*4
                for i,j,k in labels:
                    hits[(i in initial)+(j in initial)+((k-shift) % D in initial)] += 1
                assert hits == levels(D, M, shift)
                assert 0 <= previous-hits[3] <= 2*(2*M+1)
                previous = hits[3]
                count += 1
            assert previous == 0
    print(f"{count} shifted geometries with all multiplicities")


def large_instance():
    """Exact accounting at one large odd size, without allocating the grid."""
    D = 2**61-1
    h, M = D**3, int(p*D/2)
    low, high = 0, 3*M+1
    assert 6*M+1 < D and triples(M, low) >= c*D**2 > triples(M, high)
    while low+1 < high:
        mid = (low+high)//2
        if triples(M, mid) >= c*D**2:
            low = mid
        else:
            high = mid
    zero, one, two, three = levels(D, M, low)
    assert min(zero, one, two, three) >= 0
    full = three*D
    assert full <= h/400 and x*full/h < Q(1,1000)
    # The integer radius rounds the allowance upward. Rounding all indices
    # and search overhead uses at most extra bits per field.
    strips = 3*(2*M+1)
    assert D*(one+2*two)+3*full == strips*D**2
    radius, extra = isqrt(h)+1, 1+3*h.bit_length()
    common = K*full + 2*D**2 + 1 + extra
    permissions = J*(strips*(D**2+radius)-Q(3,2)*full)+strips*extra
    heights = L*(h-full)+J*(full+2*D*radius)+D*extra
    residual = D*((one+two)*L-(one+2*two)*J)+(one+two)*extra
    total = common+permissions+heights+residual
    assert total < h and (D+int(b*D)+1)*(L*D**2+extra) < h
    assert J*(D**2+radius)+extra+D*(D*L+extra) < 3*D**2
    assert d*h+8*D**2+2+(2*h).bit_length() < Q("0.55194")*h
    assert x*zero/D**2 + Q(10,D) < Q(1,3)
    assert (1-x)*(1-b)*2/3 + Q(10,D) < Q(1,3)
    print(f"finite charges including overhead fit at D={D}")


# Small deterministic dictionaries exercise the field layout and list rules.
# Densities, public lottery and report length here differ from the asymptotic code.
D = 5
H = D**3
A = frozenset(range(H))
Z = range(D)
SLOPES = range(3)
BASE = list(product(Z, repeat=2))
POINTS = list(product(Z, repeat=3))
V = {v: frozenset(i for i, pt in enumerate(POINTS) if pt[:2] == v) for v in BASE}
LAYERS = [frozenset(range(z, H, D)) for z in Z]
LABEL = {v: offsets(v, D) for v in BASE}
STRIPS = {(j,w): frozenset().union(*(V[v] for v in BASE if LABEL[v][j] == w))
          for j,w in product(SLOPES, Z)}
HORIZ = {(j,w,z): STRIPS[j,w] & LAYERS[z] for j,w,z in product(SLOPES,Z,Z)}
REQUESTS = [*V.values(), *HORIZ.values(), *(frozenset([i]) for i in A)]
DROPS = [frozenset([2*i,2*i+1]) for i in range(26)]
RESIDUAL = [frozenset([i]) for i in range(6)]


def choose(options, letters):
    # The disjoint drops outnumber the letters the field must cover.
    return next(i for i, drop in enumerate(options) if not drop & letters)


def pack(index, width):
    assert 0 <= index < 2**width
    return format(index, f"0{width}b")


def letters(word, rows):
    return {word[i] for i in rows}


class Strips:
    def __init__(self, shift):
        # Four selected strips give all multiplicities from zero to three.
        tags = LABEL[shift]
        self.selected = [(j,tags[j]) for j in SLOPES] + [(0,(tags[0]+1) % D)]
        self.hit = {v: sorted(t for t in self.selected if LABEL[v][t[0]] == t[1])
                    for v in BASE}
        assert Counter(map(len, self.hit.values())) == {0:9, 1:13, 2:2, 3:1}
        self.core = V[shift]
        self.owner = {t: [v for v in BASE if 1 <= len(self.hit[v]) <= 2
                          and self.hit[v][0] == t] for t in self.selected}
        cursor = 7 + 5*D
        self.fields = {}
        for t in self.selected:
            end = cursor + 5 + 3*len(self.owner[t])
            self.fields[t] = slice(cursor, end)
            cursor = end
        assert cursor == 97 <= H

    def encode(self, word):
        # A one-letter common set for this toy example.
        common = min(letters(word, self.core))
        fields = [pack(common, 7)]
        for layer in LAYERS:
            need = letters(word, layer-self.core) | (letters(word, layer & self.core)-{common})
            fields.append(pack(choose(DROPS, need), 5))
        for t in self.selected:
            strip = STRIPS[t]
            need = letters(word, strip-self.core) | (letters(word, strip & self.core)-{common})
            fields.append(pack(choose(DROPS, need), 5))
            for v in self.owner[t]:
                fields.append(pack(choose(RESIDUAL, letters(word, V[v])), 3))
        return "".join(fields).ljust(H, "0")

    def observe(self, msg, req):
        i,j,z = POINTS[min(req)]
        v = (i,j)
        if req == V[v]:
            hit = self.hit[v]
            if not hit:
                return None, 0, False
            # All short access goes through these slices before disclosure.
            fields = [msg[self.fields[t]] for t in hit[:2]]
            assert all(len(f) <= 3*D**2 for f in fields)
            keep = A
            for field in fields:
                keep = keep - DROPS[int(field[:5],2)]
            if len(hit) == 3:
                third = msg[self.fields[hit[2]]]
                keep = keep - DROPS[int(third[:5],2)]
                common = int(msg[:7],2)
                return keep | {common}, 3, common not in keep
            k = 5+3*self.owner[hit[0]].index(v)
            residual = RESIDUAL[int(fields[0][k:k+3],2)]
            return keep-residual, len(hit), False
        # Any served horizontal works for a singleton.
        slope = 0 if len(req) == 1 else next(j for j in SLOPES
                                             if req <= STRIPS[j,LABEL[v][j]])
        t = (slope,LABEL[v][slope])
        idx = int(msg[7+5*z:12+5*z],2)
        if t not in self.fields:
            return A-DROPS[idx], None, False
        large = A-{min(DROPS[idx])}
        field = msg[self.fields[t]]
        keep = large-DROPS[int(field[:5],2)]
        common = int(msg[:7],2)
        return keep | {common}, None, common not in keep


class Planes:
    def __init__(self, slope, chosen):
        self.blocks = [STRIPS[slope,w] for w in Z]+[LAYERS[z] for z in chosen]

    def encode(self, word):
        data = "".join(pack(choose(DROPS, letters(word, block)), 5) for block in self.blocks)
        assert len(data) == 40
        return data.ljust(H, "0")

    def observe(self, msg, req):
        for i, block in enumerate(self.blocks):
            if req <= block:
                field = msg[5*i:5*i+5]
                return A-DROPS[int(field,2)], 1 if block in self.blocks[:D] else None, False
        return None, None, False


def report(keep, table):
    # An even-parity completion for any proper set, named in H-1 bits.
    if keep is None:
        return 0
    assert keep < A
    partial = table & sum(1 << i for i in keep)
    if partial.bit_count() % 2:
        partial |= 1 << min(A-keep)
    return partial % 2**(H-1)


def reader(name, actual):
    assert 0 <= name < 2**(H-1)
    table = name | ((name.bit_count() % 2) << (H-1))
    return [(table >> i) & 1 for i in actual]


def toy():
    words = [list(range(H)), [H-1]*H, [i for i,j,z in POINTS],
             [(3*i+2*j+z) % 2 for i,j,z in POINTS]]
    words += [[t if k in V[0,0] else H-1 for k in range(H)] for t in (0,1)]
    special = Strips((0,0))
    u,v = (special.encode(word) for word in words[-2:])
    assert u[:7] != v[:7] and u[7:] == v[7:]
    assert special.observe(u,V[0,0])[0] != special.observe(v,V[0,0])[0]
    ones = 2**H-1
    tables = [0, ones, ones//3]
    t = Q(3,125)
    draws = [(t/25, Strips(v)) for v in BASE]
    draws += [((1-t)/30, Planes(j, chosen)) for j in SLOPES for chosen in combinations(Z,3)]
    assert sum(weight for weight,_ in draws) == 1 and len(set(REQUESTS)) == 225
    tests = 0
    needed, access = Counter(), Counter()
    for word in words:
        served, disclosed = Counter(), Counter()
        for weight, scheme in draws:
            msg = scheme.encode(word)
            assert len(msg) == H
            for req in REQUESTS:
                actual = [word[i] for i in sorted(req)]
                keep, reads, added = scheme.observe(msg, req)
                if req in V.values():
                    access[reads] += 1
                    if reads == 3:
                        disclosed[req] += weight
                if keep is not None:
                    served[req] += weight
                    assert set(actual) <= keep
                    if added and int(msg[:7],2) in actual:
                        needed["vertical" if req in V.values() else "horizontal or singleton"] += 1
                for table in tables:
                    out = reader(report(keep, table), actual)
                    assert keep is None or out == [(table >> i) & 1 for i in actual]
                    tests += 1
        for req in REQUESTS:
            target = 1 if len(req)==1 else (1-t*Q(9,25) if req in V.values()
                                            else t+(1-t)*Q(11,15))
            assert served[req] == target >= Q(2,3)
            if req in V.values():
                assert disclosed[req] == t/25 < Q(1,1000)
    assert len(needed) == 2 and set(access) == {0,1,2,3}
    print(f"toy protocol {tests} cases, vertical access classes {dict(access)}")
    print(f"common membership necessary in this layout {dict(needed)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    parameters()
    tilt()
    geometry()
    large_instance()
    toy()
