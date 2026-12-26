"""Unintegrated exact checks for the map and double-row measures.
Compare direct partial injections to normalized permanents on ordered boxes.
No imports from either parent construction.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial as fac, prod


def integer(z):
    assert z.denominator == 1
    return z.numerator


def transform(values, arity, rows, traces):
    """On each axis sum values of singleton inputs in each allowed trace."""
    n = len(traces)
    for i in range(rows):
        step = arity**(rows-i-1)
        out = [0]*(n**(i+1)*step)
        for offset in range(0, len(values), arity*step):
            start = (offset//arity)*n
            for t, trace in enumerate(traces):
                for x in trace:
                    for j in range(step):
                        out[start+t*step+j] += values[offset+x*step+j]
        values = out
    return values


class Law:
    def __init__(self, p, l, R):
        self.p, self.l, self.R = p, l, R
        self.h = h = l-p
        assert h >= 2
        self.beta = Q(comb(l-2, h-1), p*p*2**(l-2))
        self.a, self.b = R.numerator, R.denominator
        self.scale = fac(l-2)*(p*self.b)**(l-2)*p*self.b**2
        self.uscale = fac(l)*(p*self.b)**l
        self.slots = []
        for mask in range(1 << p):
            v = 2*self.a*mask.bit_count()
            self.slots.append([2*p*self.b*((mask >> j) & 1)-v for j in range(p)]+[v]*h)

    @cache
    def atom(self, word):
        """Directly select sets of rows with distinct images in a fixed map.
        Return the value and its logarithmic endpoint derivative R d/dR.
        """
        p, l, h = self.p, self.l, self.h
        assert len(word) == l
        terms = []
        for k in range(p+1):
            count = sum(len({word[i] for i in s}) == k for s in combinations(range(l), k))
            terms.append(Q((-1)**(p-k)*count*h*comb(l, p)*fac(l-k-1), fac(l))
                         * (self.R/p)**(l-k))
        return sum(terms), sum((l-k)*c for k, c in enumerate(terms))

    def pin(self, outside):
        return integer(self.scale*self.atom((0, 0)+outside)[0]/self.beta)

    def per(self, masks, omit):
        keep = tuple(i for i in range(self.l) if i not in omit)
        assert len(masks) == len(keep)
        return sum(prod(self.slots[m][c] for m, c in zip(masks, order, strict=True))
                   for order in permutations(keep))

    @cache
    def z(self, masks):
        p, a, b = self.p, self.a, self.b
        if 0 in masks:
            return 0
        B = [self.per(masks, (c, p)) for c in range(p)]
        D = self.per(masks, (p, p+1))
        return 2*a*b*p*B[0]+a*a*((self.h-1)*D-sum(B))

    def check_all_rows(self):
        """All ordered singleton boxes on the remaining board in the within-row case."""
        p, l = self.p, self.l
        T = [[i for i in range(p) if mask >> i & 1] for mask in range(1 << p)]
        data = [self.atom(w) for w in product(range(p), repeat=l)]
        total = sum(a for a, _ in data)
        assert total == sum(comb(l, k)*(1-self.R)**k*self.R**(l-k) for k in range(p+1))
        deriv = [integer(4*self.uscale*b/(p*l*(l-1)*self.beta)) for _, b in data]
        actual = transform(deriv, p, l, T)
        table = {}
        for masks, value in zip(product(range(1 << p), repeat=l), actual, strict=True):
            key = tuple(sorted(masks))
            if key not in table:
                table[key] = self.per(key, ())
            assert value == table[key]
        return len(actual)


def allowed(states, n):
    """Conjunctions on a row, quotiented only by identical truth tables."""
    result = set()
    for row in product((-1, 0, 1), repeat=n):
        yes = sum(1 << i for i, v in enumerate(row) if v == 1)
        no = sum(1 << i for i, v in enumerate(row) if v == -1)
        result.add(tuple(i for i, x in enumerate(states) if x & yes == yes and not x & no))
    return sorted(result)


def check(n, m):
    N = m-2
    R = Q(n, m)
    large = Law(n, m, R)
    small = Law(n-2, m-1, R*Q(n-2, n-1))
    rows = small.check_all_rows()
    singles = [1 << i for i in range(n)]
    pairs = list(combinations(range(1, n), 2))  # avoid the pinned hole
    states = singles + [(1 << s)+(1 << t) for s, t in pairs]
    T = allowed(states, n)
    masks = [sum(1 << x for x in trace if x < n) for trace in T]
    arity = len(states)
    words = [0]*(arity**N)
    moves = [0]*(arity**N)
    powers = [arity**(N-1-i) for i in range(N)]
    for w in product(range(n), repeat=N):
        words[sum(i*j for i, j in zip(w, powers, strict=True))] = large.pin(w)
    terms = [[] for _ in T]
    # Twice the perturbation. The singleton resolutions have positive sign.
    for k, (s, t) in enumerate(pairs):
        keep = [i for i in range(n) if i not in (s, t)]
        assert keep[0] == 0
        restricted = [sum(1 << j for j, h in enumerate(keep) if mask >> h & 1)
                      for mask in masks]
        for j, trace in enumerate(T):
            L = int(s in trace)+int(t in trace)-2*int(n+k in trace)
            if L:
                terms[j].append((L, restricted))
        for w in product(range(n-2), repeat=N-1):
            mass = small.pin(w)
            for i in range(N):
                at = sum(keep[x]*powers[j+(j >= i)] for j, x in enumerate(w))
                for v, sign in ((s, 1), (t, 1), (n+k, -2)):
                    moves[at+v*powers[i]] += sign*mass
    assert sum(moves) == 0
    boxes = transform(words, arity, N, T)
    changes = transform(moves, arity, N, T)
    count = isolated = 0
    for idx, box in enumerate(product(range(len(T)), repeat=N)):
        expected = large.z(tuple(sorted(masks[q] for q in box)))
        assert boxes[idx] == expected
        delta = 0
        for i, j in enumerate(box):
            for coef, restrict in terms[j]:
                delta += coef*small.z(tuple(sorted(restrict[q] for q in box[:i]+box[i+1:])))
        assert changes[idx] == delta
        count += delta != 0
        isolated += delta != 0 and not all(masks[j] for j in box)
    assert isolated
    base = len(T)
    double = T.index((n,))
    free = T.index(tuple(range(arity)))
    idx = double*base**(N-1)+free*sum(base**i for i in range(N-1))
    assert boxes[idx] == 0 and changes[idx] != 0
    print((n, m), 'ordinary boxes', rows, 'collision boxes', len(boxes),
          'changed', count, 'no singleton trace', isolated,
          'forced double correction', Q(changes[idx], 2*small.scale))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n, m in ((3, 5), (3, 6), (3, 7), (4, 6)):
        check(n, m)
