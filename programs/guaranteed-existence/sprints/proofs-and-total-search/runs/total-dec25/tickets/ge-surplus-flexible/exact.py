"""Direct atom and collision checks. Run from any working directory."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, exp, factorial, fsum, log, prod, sqrt
from pathlib import Path
from runpy import run_path

parent = Path(__file__).resolve().parents[1] / "ge-surplus"
numerator = run_path(str(parent / "check.py"))["numerator"]


def correction(n, d, s):
    """Integer coefficients of n^m sum_a P_as(sqrt(n) q) by hole counts and q power."""
    m = n+d
    result = defaultdict(int)
    for a in range(n):
        start = ((0,)*n, 0)
        state = {start: 1}
        ha = tuple(n*(j == a)-1 for j in range(n))
        for slot in range(m):
            following = defaultdict(int)
            for (counts, power), value in state.items():
                for j in range(n):
                    new = list(counts)
                    new[j] += 1
                    key = tuple(new)
                    if slot < n:
                        following[key, power] += value*(n*(slot == j)-1)
                        following[key, power+1] += value*ha[j]
                    else:
                        following[key, power] += value*(ha[j] if slot < n+s else 1)
            state = following
        for key, value in state.items():
            result[key] += value
    return result


def atoms(n, d):
    """One common denominator, base and coefficients of binom(m,n) Q in q."""
    m = n+d
    both = {s: correction(n, d, s) for s in (2, 3)}
    scale = n**m * factorial(m) * n
    by_counts = {}
    for w in combinations_with_replacement(range(n), m):
        counts = tuple(w.count(i) for i in range(n))
        base = numerator(w, n)*factorial(m)//factorial(n)*n
        multiplier = prod(factorial(c) for c in counts)*comb(m, n)
        by_counts[counts] = (base, *(multiplier*both[2+k%2][counts, k] for k in range(n+1)))
    weights = {w: by_counts[tuple(w.count(i) for i in range(n))]
               for w in product(range(n), repeat=m)}
    return scale, weights


def sums(rows):
    return tuple(map(sum, zip(*rows)))


def horner(values, q):
    acc = 0
    for value in reversed(values):
        acc = acc*q+value
    return acc


def integrated(values, n, d):
    """Exact constant and coefficient of exp(-d²/n) for the single endpoint."""
    constant, coeff = F(values[0]), F(0)
    tail = F(0)
    for k, c in enumerate(values[1:]):
        tail += F(d*d, n)**k/factorial(k)
        moment = F(c*factorial(k), d**k)
        constant -= moment
        coeff += moment*tail
    return constant, coeff


def hessian(masks, n, d, q):
    """Independent slot calculation for (5), D²/2, at rational shift q.

    Test the first two rows at hole 0. Use f_i, not twice f_i, for the raw mass.
    The derivative of a hole slot is 1_{l=0} - (1-q*n*A)/n.
    """
    m, N = n+d, len(masks)
    assert N == m-2
    v = tuple(h.bit_count() for h in masks)
    hs = [tuple(n*((h >> j) & 1)-v[i] for i, h in enumerate(masks)) for j in range(n)]

    @cache
    def per(slots):
        if not slots:
            return 1
        return sum(col[0]*per(tuple(c[1:] for c in slots[:i]+slots[i+1:]))
                   for i, col in enumerate(slots) if col[0])

    ans = 0
    for a, sign in product(range(n), (-1, 1)):
        A = n*(a == 0)-1
        r = 1-sign*q*A
        holes = [tuple(x+sign*q*y for x, y in zip(col, hs[a])) for col in hs]
        for s in (2, 3):
            num_v = d-s

            def bracket(omit, hit_h, hit_v):
                cols = [col for j, col in enumerate(holes) if j not in omit]
                cols += [hs[a]]*(s-hit_h)+[v]*(num_v-hit_v)
                assert len(cols) == N
                return per(tuple(sorted(cols)))

            # Differentiate two prefactor slots, one of each kind, or two holes.
            term = 0
            for k in range(3):
                if k <= s and 2-k <= num_v:
                    term += comb(s, k)*comb(num_v, 2-k)*A**k*bracket((), k, 2-k)
            for j in range(n):
                term += (n*(j == 0)-r)*(s*A*bracket((j,), 1, 0)
                                         + num_v*bracket((j,), 0, 1))
            for j, k in combinations(range(n), 2):
                term += (r*r-n*r*(j == 0 or k == 0))*bracket((j, k), 0, 0)
            ans += (1 if s == 2 else sign)*term
    # Pairs in D²/2 are unordered. The two signs in Q cost a factor 2.
    return F(ans*comb(m, n), n**m * factorial(m)*n)


def moments(n, d, steps):
    """Numerical average of each q^k integral, by Simpson on the truncated normal."""
    lam = d/sqrt(n)
    width = sqrt(log(log(d)))
    samples = [-width+2*width*i/steps for i in range(steps+1)]
    weights = [exp(-z*z/6)*(1 if i in (0, steps) else 2+2*(i % 2))
               for i, z in enumerate(samples)]
    out = []
    for k in range(n+1):
        def integral(z):
            u = lam*(lam+z)
            return factorial(k)/d**k*(1-exp(-u)*fsum(u**i/factorial(i) for i in range(k+1)))
        out.append(fsum(w*integral(z) for w, z in zip(weights, samples))/fsum(weights))
    return out


def check(n, d):
    m, N = n+d, n+d-2
    scale, weights = atoms(n, d)
    assert sums(weights.values()) == (scale,)+(0,)*(n+1)
    maps = list(product(range(n), repeat=n+1))
    for w in maps:
        got = sums(weights[w+rest] for rest in product(range(n), repeat=d-1))
        want = scale*numerator(w, n)//(factorial(n)*n**(n+1))
        assert got == (want,)+(0,)*(n+1)
    # Symmetry covers all choices of retained rows. Check one larger marginal.
    assert any(any(sums(weights[w+r] for r in product(range(n), repeat=d-2))[1:])
               for w in product(range(n), repeat=n+2))

    full = 2**n-1
    sets = [tuple(j for j in range(n) if h >> j & 1) for h in range(full+1)]
    peak = initial = averaged = 0
    mom = moments(n, d, 512)
    assert max(abs(a-b) for a, b in zip(mom, moments(n, d, 256))) < 1e-10
    checks = count = 0
    beta = F(comb(N, d-1), n*n*2**N)
    for masks in combinations_with_replacement(range(full+1), N):
        count += 1
        if not masks[0]:
            continue
        values = sums(weights[0, 0, *w] for w in product(*(sets[h] for h in masks)))
        if masks.count(full) >= d-1:
            assert not any(values[1:])
        if masks.count(full) >= d:
            assert not values[0]
        if n == 2 or len(set(masks)) == 1 or count % 203 == 0:
            for q in range(n+1):
                assert hessian(masks, n, d, q) == F(horner(values[1:], q), scale)
                checks += 1
        a, b = integrated(values, n, d)
        peak = max(peak, abs(float(a/scale)+exp(-d*d/n)*float(b/scale)))
        initial = max(initial, abs(values[0])/scale)
        averaged = max(averaged, abs(values[0]-fsum(c*w for c, w in zip(values[1:], mom)))/scale)
    assert count == comb(N+full, N)
    print(f"n={n} d={d} maps={len(weights)} boxes={count} Hessian={checks} "
          f"centered/beta={initial/float(beta):.7g} endpoint/beta={peak/float(beta):.7g} "
          f"averaged/beta={averaged/float(beta):.7g}")


if __name__ == "__main__":
    for size in ((2, 4), (3, 4), (3, 5), (4, 4)):
        check(*size)
