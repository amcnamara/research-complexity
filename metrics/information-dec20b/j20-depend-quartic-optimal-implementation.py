"""Small exact tree replays for the polynomial-work product address bound."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import ceil, comb, factorial, prod


def trees(k):
    if k == 1:
        yield ()
        return
    for code in product(range(k), repeat=k-2):
        alive = set(range(k))
        edges = []
        for i, v in enumerate(code):
            leaf = min(alive.difference(code[i:]))
            edges.append(tuple(sorted((leaf, v))))
            alive.remove(leaf)
        yield tuple(sorted(edges+[tuple(sorted(alive))]))


def covariance_indices(k, ordered):
    """Index of the smallest edge on each path. Diagonals use the constant 1."""
    c = [[None]*k for _ in range(k)]
    parts = [{v} for v in range(k)]
    for i in reversed(range(k-1)):
        u, v = ordered[i]
        a, b = parts[u], parts[v]
        assert a.isdisjoint(b)
        for x, y in product(a, b):
            c[x][y] = c[y][x] = i
        for x in a | b:
            parts[x] = a | b
    return c


def integral(k, ordered):
    """Integrate E prod_v (x+iY_v)^(4-deg_v) over one sorted edge simplex."""
    c = covariance_indices(k, ordered)
    degrees = Counter(v for edge in ordered for v in edge)
    powers = tuple(4-degrees[v] for v in range(k))

    @lru_cache(None)
    def wick(remaining):
        if not remaining:
            return {(0, (0,)*(k-1)): 1}
        a, tail = remaining[0], remaining[1:]
        terms = Counter({(d+1, e): m for (d, e), m in wick(tail).items()})
        for j, b in enumerate(tail):
            index = c[a][b]
            for (d, e), m in wick(tail[:j]+tail[j+1:]).items():
                exponent = list(e)
                if index is not None:
                    exponent[index] += 1
                terms[d, tuple(exponent)] -= m
        return terms

    vertices = tuple(v for v, power in enumerate(powers) for _ in range(power))
    answer = Counter()
    for (degree, e), mult in wick(vertices).items():
        # Integral over 0 < u1 < ... < u_(k-1) < 1.
        denominator = prod(j+sum(e[:j]) for j in range(1, k))
        answer[degree] += Q(mult, denominator)
    scale = (-1)**(k-1)*prod(Q(24, factorial(p)) for p in powers)/factorial(k)
    return {d: scale*m for d, m in answer.items()}


def test_heat():
    # Separate calculation via log of the Gaussian moments for the quartic x^4.
    moments = [{0: Q(1)}]
    log = [{}]
    simplices = 0
    for k in range(1, 5):
        moments.append({4*k-2*j: Q(factorial(4*k), factorial(k)*factorial(4*k-2*j)
                                     *factorial(j)*(-2)**j) for j in range(2*k+1)})
        coeff = Counter(moments[k])
        for i in range(1, k):
            for d, v in log[i].items():
                for r, w in moments[k-i].items():
                    coeff[d+r] -= Q(i, k)*v*w
        log.append(coeff)
        got = Counter()
        for edges in trees(k):
            for ordered in permutations(edges):
                got.update(integral(k, ordered))
                simplices += 1
        assert coeff == got and max(d for d in got if got[d]) == 2*k+2
    return simplices


def derivative(z, slots):
    # F(z)=z0 z1 z2 z3, small Gaussian integers, repeated indices vanish.
    if len(set(slots)) != len(slots):
        return 0
    return prod(z[i] for i in range(4) if i not in slots)


def test_contractions():
    # Complex arithmetic stays integral here. Products have modulus at most
    # sqrt(2)^12 before sums over at most 4^4 assignments.
    checks = 0
    for k in range(1, 6):
        all_trees = list(trees(k))
        assert len(set(all_trees)) == (1 if k == 1 else k**(k-2)) == len(all_trees)
        z = [[complex((i % 2)*2-1, ((v+i) % 3)-1) for i in range(4)] for v in range(k)]
        for edges in all_trees:
            neighbors = [[] for _ in range(k)]
            for a, b in edges:
                neighbors[a].append(b)
                neighbors[b].append(a)

            @lru_cache(None)
            def message(v, parent, slot):
                children = [w for w in neighbors[v] if w != parent]
                fixed = () if slot is None else (slot,)
                return sum(derivative(z[v], fixed+idx) *
                           prod(message(w, v, i) for w, i in zip(children, idx))
                           for idx in product(range(4), repeat=len(children)))

            values = [0]*5
            for colors in product(range(4), repeat=k-1):
                local = [[] for _ in range(k)]
                for (u, v), color in zip(edges, colors):
                    local[u].append(color)
                    local[v].append(color)
                terms = [derivative(z[v], local[v]) for v in range(k)]
                values[0] += prod(terms)
                for v in range(k):
                    others = prod(terms[:v]+terms[v+1:])
                    for i in range(4):
                        values[i+1] += others*derivative(z[v], local[v]+[i])
            assert values[0] == message(0, -1, None)
            assert values[1:] == [sum(message(v, -1, i) for v in range(k))
                                  for i in range(4)]
            checks += 5
    return checks


def test_resources():
    count = 0
    for exponent in range(1024, 2049, 17):
        n = 1 << exponent
        N = n.bit_length()
        m = n << (exponent % 2)
        L = ((n+1)**80-1).bit_length()
        K = 16*m*N
        t = Q(1, 1 << (ceil(Q(exponent, 32))-26))
        b = ceil(100*n*t*t)
        # sum(n(2k-1)) = n*N^2 and sum((k-2)_+ + k-1) = (N-1)^2
        B = K*L*(n + n*N*N + (N-1)**2)
        assert 2*B+b-1 <= comb(n-1, 3)
        assert b < n and (n * t**32) >= 1 << (32*25)
        assert (n * (t**4 / (1 << 99))**8) >= 2**8
        count += 1
    return count


if __name__ == "__main__":
    print("integrated tree simplices", test_heat())
    print("complex tensor checks", test_contractions())
    print("bit budgets", test_resources())
