"""Independent exact tests for sim-check-pool. Use Python 3.10+ with assertions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil, comb, factorial


def submasks(mask):
    x = mask
    while True:
        yield x
        if x == 0:
            return
        x = (x-1) & mask


def queries(terms, known=0, ones=0):
    """Every nonempty prefix of a full input tree. A term is (mask, wanted)."""
    for mask, wanted in terms:
        if (ones ^ wanted) & known & mask:
            continue
        todo = mask & ~known
        if not todo:
            return
        break
    else:
        return

    def block(rest, k, x):
        if rest:
            edge = rest & -rest
            for answer in (0, edge):
                yield k, k | edge, x | answer
                yield from block(rest ^ edge, k | edge, x | answer)
        else:
            yield from queries(terms, k, x)

    yield from block(todo, known, ones)


def check_prefixes():
    B = 5
    E = list(combinations(range(B), 2))
    L = len(E)
    full = (1 << L)-1
    ends = [{v for i, e in enumerate(E) if x >> i & 1 for v in e} for x in range(1 << L)]
    stars = [sum(1 << i for i, e in enumerate(E) if v in e) for v in range(B)]
    wedges = [(1 << i, 1 << j) for i, j in combinations(range(L), 2)
              if E[i][1] == E[j][0]]
    formulas = [
        [(1 << i, 1 << i) for i in reversed(range(L))],
        [(m, m) for m in stars],
        [(i | j, j) for i, j in wedges],
        [(m, m & 341) for m in stars] + [(i | j, i) for i, j in wedges],
    ]
    pairs = crossings = cases = 0
    for terms in formulas:
        width = max(m.bit_count() for m, _ in terms)
        paths = list(queries(terms))
        for a in (2, 3, 4):  # probability a/16
            def mass(mask, ones):
                t = (mask & ones).bit_count()
                return a**t * (16-a)**(mask.bit_count()-t)

            by_length = Counter()
            for _, q, x in paths:
                m = q.bit_count()
                by_length[m] += mass(q, x)
            for m, t in by_length.items():
                assert Fraction(t, 16**m) <= (1-Fraction(1, 8**width))**((m-1)//width)
            for l in (3, 4):
                live_masks = [sum(1 << i for i, e in enumerate(E) if set(e) <= set(A))
                              for A in combinations(range(B), l)]
                for s in range(2, l+1):
                    cases += 1
                    unions = [set() for _ in live_masks]
                    sum_mass = 0
                    for before, q, x in paths:
                        pairs += 1
                        matches = 0
                        for j, live in enumerate(live_masks):
                            if len(ends[before & live]) >= s or len(ends[q & live]) < s:
                                continue
                            matches += 1
                            crossings += 1
                            fixed = q & ~live
                            t = (q & live).bit_count()
                            assert t <= s*s
                            assert mass(fixed, x)*16**t <= 8**t * mass(q, x)
                            other = full ^ live ^ fixed
                            sum_mass += mass(fixed, x) * 16**other.bit_count()
                            unions[j].update((fixed & x) | z for z in submasks(other))
                        # Union over s-subsets of endpoints with exact containment.
                        assert matches <= comb(len(ends[q]), s)*comb(B-s, l-s)
                    actual = 0
                    for live, hit in zip(live_masks, unions):
                        fixed = full ^ live
                        for z in submasks(fixed):
                            possible = any(not ((z ^ x) & q & fixed)
                                           and len(ends[q & live]) >= s for _, q, x in paths)
                            assert possible == (z in hit)
                            actual += possible * mass(fixed, z)
                    assert actual <= sum_mass
    return cases, pairs, crossings


class Positive:
    """Bit-parallel truth table evaluation. Each call charges one binary gate."""
    def __init__(self, n):
        self.one = (1 << (1 << n))-1
        self.x = [(self.one // ((1 << (1 << i))+1)) << (1 << i) for i in range(n)]
        self.gates = 0

    def meet(self, a, b):
        self.gates += 1
        return a & b

    def join(self, a, b):
        self.gates += 1
        return a | b

    def score(self, T, guard, branches):
        """Eleven cuts with one shared pair of frozen branches."""
        if T.bit_count() > 10:
            return [0]*11
        out = [0]*11
        monomial = {0: self.one}
        for z in reversed(list(submasks(T))):
            k = z.bit_count()
            if z:
                pivot = z & -z
                monomial[z] = self.meet(monomial[z ^ pivot], self.x[pivot.bit_length()-1])
                out[k-1] = self.join(out[k-1], monomial[z])
            # guard[z] selects a fixed wire at construction time.
            wire = branches[1-guard[z]]
            out[k] = self.join(out[k], self.meet(monomial[z], wire))
        return out


def check_scores():
    rows = 0
    for n in range(4):
        # Even the table used for the hardwired branch selection may be arbitrary.
        N = 1 << n
        for table in product((0, 1), repeat=N):
            for a, b in product((0, 1), repeat=2):
                circuit = Positive(n)
                cuts = circuit.score(N-1, table, (a*circuit.one, b*circuit.one))
                for x in range(N):
                    score = x.bit_count() + (a if table[x] else b)
                    assert [(word >> x) & 1 for word in cuts] == [int(score > j) for j in range(11)]
                    rows += 1
    for n in range(4, 12):
        c = Positive(n)
        N = 1 << n
        truth = [int(x.bit_count() >= n//2) for x in range(N)]
        pair = (c.meet(c.x[1], c.x[2]), c.join(c.x[0], c.x[2]))
        cuts = c.score(N-1, truth, pair)
        assert c.gates-2 == (4*N-2 if n <= 10 else 0)
        for x in range(N):
            score = x.bit_count() + ((pair[1-truth[x]] >> x) & 1) if n <= 10 else 0
            assert all(((word >> x) & 1) == (score > j) for j, word in enumerate(cuts))
            rows += 1
    return rows


def cliques(vertices, k, edges):
    return [sum(1 << edges.index(e) for e in combinations(c, 2))
            for c in combinations(vertices, k)]


def exact_law():
    """A finite control with one outside vertex and a rare expensive draw.

    The law at V=25 chooses the positive clique DNF with weight 2, the
    labelled guard and its negation with weight N-1 each. The denominator
    is 2N. Pair cancellation gives signed advantage exactly 1/N.
    """
    v, V, B = 5, 25, 6
    n, N, H = comb(v, 2), comb(V, 2), (V+1)//2 - (v+1)//2
    assert 3*(comb(H, 2)+H*B) >= N and 3*comb(H+B, 2) <= 2*N
    expensive = comb(V, (V+1)//2)*comb((V+1)//2, 2)-1
    mean = Fraction(2*expensive + 11*(N-1), 2*N)  # include the NOT
    assert expensive > 4*mean
    small = list(combinations(range(v), 2))
    big = list(combinations(range(B), 2))
    arg = [big.index(e) for e in ((0, 1), (0, 2), (0, 3), (2, 4), (3, 5), (1, 5))]

    def guard(x):
        a, b, c, d, e, f = (x >> i & 1 for i in arg)
        return a | (b & c) | (d & (e | f))

    def triangle(table, x):
        return int(any(x & m == m for m in table))

    tiny = cliques(range(v), 3, small)
    large = cliques(range(B), 3, big)
    truth = [triangle(tiny, x) for x in range(1 << n)]
    maps = [[small.index(tuple(sorted((perm[i], perm[j])))) for i, j in small]
            for perm in permutations(range(v))]
    loads = Counter()
    configs = total = 0
    for outside in range(B):
        live = [i for i in range(B) if i != outside]
        slots = [big.index(e) for e in combinations(live, 2)]
        stars = sum(1 << j for j, e in enumerate(big) if outside in e)
        # For this small test a pool outsider with at most one neighbour cannot
        # join a triangle. This condition differs from the asymptotic cutoffs.
        for z in submasks(stars):
            if z.bit_count() > 1:
                continue
            configs += 1
            weight = 3**(v-z.bit_count())  # unnormalised, p = 1/4
            table = []
            for x, target in enumerate(truth):
                word = z | sum(1 << i for j, i in enumerate(slots) if x >> j & 1)
                assert target == triangle(large, word)
                table.append(guard(word))
            T = [j for j in range(n)
                 if any(bit != table[x ^ (1 << j)] for x, bit in enumerate(table))]
            circuit = Positive(n)
            cuts = circuit.score(sum(1 << j for j in T), table, (0, circuit.one))
            for x, bit in enumerate(table):
                # The positive guard plus the scored negative output cancel.
                y = sum(w >> x & 1 for w in cuts)
                assert bit + y == 1 + sum(x >> i & 1 for i in T)
            for perm in maps:
                loads[sum(1 << perm[j] for j in T)] += weight
                total += weight
    assert total == B*(3**v + v*3**(v-1))*factorial(v)
    M = sum(w*T.bit_count() for T, w in loads.items())
    for x, y in enumerate(truth):
        load = sum(w*(x & T).bit_count() for T, w in loads.items())
        assert n * load == M*x.bit_count()
        # Exact expectation times 2*N*total. The threshold depends only on weight.
        score = (N-1)*(total+load) + 2*total*y
        midpoint = N*total + (N-1)*load
        assert score - midpoint == (2*y-1)*total
    return configs, configs*len(maps)*(1 << n), len(loads), mean


def margins():
    """Use the extremal losses together. Check integer ceilings exactly."""
    cases = 0
    for v in (16, 17, 24, 25, 63, 64, 255, 256, 1000):
        n, N = comb(v, 2), comb(v*v, 2)
        for scale in (1, 2047, 2048, 2049, N//2, N):
            gamma = Fraction(scale, N)
            J = ceil(2**16*(n+1)/gamma**2)
            assert J*gamma**2 > 12**2*32*(n+3)  # exp(-t) <= 2^(-t)
            for span in {0, min(n, scale//2048)}:
                for a in {0, (n-span)//2, n-span}:
                    slope = Fraction(512, N)
                    threshold = ceil(J*(Fraction(1, 2)+slope*a))
                    yes = (1+gamma)/2 + slope*a - gamma/4 - gamma/8
                    no = (1-gamma)/2 + slope*(a+span) + gamma/8
                    assert ceil(no*J) < threshold <= ceil(yes*J)
                    cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for m in range(1 << 10):
        assert set(submasks(m)) == {i for i in range(m+1) if i & m == i}
    print("path cases, prefixes, first hits", *check_prefixes())
    print("score rows", check_scores())
    print("backgrounds, labelled rows by symmetry, masks, mean total cost", *exact_law())
    print("margin checks", margins())
