"""Counting controls for h-ary projections, repeated names and first-name paths."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial
from random import Random


def projected():
    rng = Random(5824)
    n = 3
    trials = 0
    extra = strict = 0
    for h in (3, 4):
        all_words = list(product(range(n), repeat=2*h))
        sets = list(combinations(range(2*h), h))

        def project(x, cols):
            return tuple(x[i] for i in cols)

        for t in range(1, 34):
            group = rng.choices(all_words, k=2*t)
            group.extend(group[:5])
            allowed = {c: {project(x, c) for x in group} for c in sets}

            def passes(x):
                return all(project(x, c) in allowed[c] for c in sets)
            assert all(map(passes, group))
            count = sum(map(passes, all_words))
            first = {x[:h] for x in group}
            second = {x[h:] for x in group}
            pair_bound = sum(x[:h] in first and x[h:] in second for x in all_words)
            assert len(set(group)) <= count <= pair_bound == len(first)*len(second)
            strict += count < pair_bound
            extra += count > len(set(group))
            trials += 1
    print("groups, strictly below batch bound, larger than group", trials, strict, extra)
    assert strict and extra


def repeated():
    total = 0
    for k in range(3, 7):
        for h in range(3, 7):
            images = Counter()
            for f in product(range(k), repeat=k):
                im = frozenset(range(k))
                for _ in range(h):
                    im = frozenset(f[i] for i in im)
                images[im] += 1
                total += 1
            for a in range(1, k+1):
                counts = {images[frozenset(v)] for v in combinations(range(k), a)}
                assert len(counts) == 1
            banned = frozenset((0, 1))
            observed = sum(n for im, n in images.items() if not im & banned)
            by_size = sum(images[frozenset(range(a))]*comb(k-2, a) for a in range(1, k+1))
            assert observed == by_size
    print("function and chain-length pairs", total)

    # Six labels and two forbidden triples. Conditioning the Poisson counts
    # on their total gives the multinomial weights below.
    def compositions(n, s):
        if s == 1:
            yield (n,)
        else:
            for j in range(n+1):
                for v in compositions(n-j, s-1):
                    yield (j,)+v
    denominator = passing = 0
    for v in compositions(12, 6):
        count = factorial(12)
        for part in v:
            count //= factorial(part)
        denominator += count
        if not all(v[:3]) and not all(v[3:]):
            passing += count
    assert denominator == 6**12
    # Compare to inclusion-exclusion over omitted labels.
    assert passing == sum((-1)**(i+j)*comb(3, i)*comb(3, j)*(6-i-j)**12
                          for i in range(1, 4) for j in range(1, 4))
    print("passing and all first-field strings", passing, denominator)


def scales():
    seen = 0
    for h, d, a, w in product(range(3, 25), (2, 7), (0, 1, 8), (1, 3, 7)):
        A = 1000*(h+1)**2
        H = A*(h+1)
        for _ in range(h-1):
            H += 3
        assert H == 1000*(h+1)**3+3*(h-1)
        base = 4*(H+10)
        tau = d*base
        for g, offset in product((101, 5000), (0, 1, base//2, base-1)):
            b = base*g+offset
            ell = d*b
            top = ell-6*g
            T = top//(8*g)
            first = top-8*g*(T-1)
            assert 8*g <= first < 16*g and h < T <= tau
            assert top-8*g*(h-1) >= ell-8*h*g
            assert (2*H+4)*g+3*(T+2) < b
            assert ell <= 2*tau*g and ell-b >= 2*g+2
            P = tau*(a+4*h+10)
            assert P*g >= (a+2*h+1)*ell
            K = 8*tau*(a*(1+(2<<w)*w)+2)
            L = (a*ell+4)*(1 if w == 1 else 1<<w)
            B = w*L
            G = max(2*h*P, K*(B//(g//2-w+1)+2))
            assert G >= 2*h*P and G.bit_length() < 5*ell
            assert A > max(38*h*h+1, 16*h*h+2*h+4, 20*h*h+8*h+1)
            seen += 1
    print("parameter and rounding cases", seen)


if __name__ == "__main__":
    projected()
    repeated()
    scales()
