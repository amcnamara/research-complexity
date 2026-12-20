"""Exact linked path controls with a binary index, flag, sign, seed and pad."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb, factorial, prod, lcm
from pathlib import Path
from runpy import run_path

parent = run_path(str(Path(__file__).with_name("i20-rank-repeats.py")))
add, plus, rows = parent["add"], parent["plus"], parent["rows"]


def advance(mu, bit):
    out = {}
    for p, w in mu.items():
        h = len(p)//2
        q = p[bit*h:(bit+1)*h]
        z = sum(q)
        if z:
            add(out, tuple(x/z for x in q), w*z)
    return out


def cell_counts(prob, M, count):
    m = len(prob[0])
    for word in combinations_with_replacement(range(m), count):
        freq = tuple(word.count(i) for i in range(m))
        ways = factorial(count)//prod(factorial(t) for t in freq)
        weights = tuple(ways*prod(p[i] for i in word) for p in prob)
        # Factor out the sign-free product to compute the envelope.
        ratios = [F(2, m*M)/prob[2][i] for i in word]
        yield freq, weights, prod(1+x for x in ratios), sum(ratios)


def correction(bits, split, M, d, j):
    r = d+1
    c = 2**min(d-1, bits)
    allrows = list(rows(bits, split, M))
    h = len(allrows[0])//c
    cells = [tuple(tuple(c*z for z in p[a*h:(a+1)*h]) for p in allrows)
             for a in range(c)]
    out, cover = {}, {}
    lam = [F((-1)**(r-l)*l**(r-1), factorial(l-1)*factorial(r-l))
           for l in range(1, r+1)]
    for i in range(r):
        assert sum(w/l**i for l, w in enumerate(lam, 1)) == int(i == 0)
    for l, weight in enumerate(lam, 1):
        for pattern in product(*(cell_counts(probs, M, l) for probs in cells)):
            p = tuple(F(t, c*l) for f, _, _, _ in pattern for t in f)
            a, b, base = (prod(v[i] for _, v, _, _ in pattern) for i in range(3))
            delta = base-(a+b)/2
            bound = base*(prod(x for _, _, x, _ in pattern)
                          -1-sum(y for _, _, _, y in pattern))
            assert abs(delta) <= bound
            add(out, p, delta*weight/2**j)
            add(cover, p, bound*abs(weight)/2**j)
    assert sum(out.values()) == 0 and not parent["tensor"](out, 1)
    assert parent["tensor"](out, r) == parent["tensor"](
        {allrows[0]: -F(1, 2**(j+1)), allrows[1]: -F(1, 2**(j+1)),
         allrows[2]: F(1, 2**j)}, r)
    return out, cover


def lift(mu, j, prefix, r, envelope=False):
    a = [F((-1)**(l-1)*r*comb(r, l), l) for l in range(1, r+1)]
    a.insert(0, -sum(a))
    result = {}
    for p, w in mu.items():
        size = len(p)
        for l, weight in enumerate(a):
            q = [F(0)]*(size*2**j)
            q[prefix*size:(prefix+1)*size] = [F(l, r)*v for v in p]
            q[(prefix ^ 1)*size] = 1-F(l, r)
            add(result, tuple(q), w*(abs(weight) if envelope else weight))
    return result


def records(mu, start, count, roots=0):
    """Entire observed x,z plus each branch attached at the specified bit.
    roots counts extra observations before the index in the independent pad.
    """
    # Accumulate integer numerators per common denominator, then reduce.
    sums = {}
    for p, w in mu.items():
        scale = lcm(*(x.denominator for x in p))
        numer = [int(z*scale) for z in p]
        for x, v in enumerate(numer):
            if not v:
                continue
            options = []
            den = w.denominator*scale
            for j in [0]*roots+list(range(start, start+count)):
                width = len(p) >> j
                lo = x//width*width
                row = numer[lo:lo+width]
                den *= sum(row)
                options.append([(i, y) for i, y in enumerate(row) if y])
            partial = sums.setdefault(den, defaultdict(int))
            for picks in product(*options):
                key = (x,)+tuple(i for i, _ in picks)
                partial[key] += w.numerator*v*prod(y for _, y in picks)
    out = {}
    for den, partial in sums.items():
        for key, value in partial.items():
            add(out, key, F(value, den))
    return out


def build(m, split, d, M):
    r = d+1
    shifts, env = {}, {}
    previous = {}
    for j in range(m+1):
        # Sign averaging makes the desired corrections identical at all
        # nodes of depth j, but the incoming branch correction can differ.
        goal = correction(m-j, split, M, d, j)
        here = {}
        for u in range(2**j):
            corr, bound = here[u] = goal
            if j == 0:
                shifts, env = corr, bound
                continue
            old, guard = previous[u >> 1]
            diff = plus(corr, advance(old, u & 1), -1)
            cover = plus(bound, advance(guard, u & 1))
            assert not records(diff, 0, min(d-1, m-j+1))
            shifts = plus(shifts, lift(diff, j, u, r))
            env = plus(env, lift(cover, j, u, r, True))
        previous = here
    atoms = plus(env, shifts)
    assert min(atoms.values()) > 0 and sum(atoms.values()) == sum(env.values())
    D = 2**(m+1)*(2**m*M)**(r*2**d)*factorial(r)**3
    assert all((D*w).denominator == 1 for w in atoms.values())
    total = int(D*sum(atoms.values()))
    B = (total-1).bit_length()
    extra = F(2**B-total, D)
    fixed = (F(1),)+(F(0),)*(2**(m+1)-1)
    add(atoms, fixed, extra)
    add(env, fixed, extra)
    left, right, nominal = rows(m, split, M)
    actual = plus(atoms, {left: F(1, 2), right: F(1, 2)})
    ref = plus(env, {nominal: F(1)})
    assert sum(actual.values()) == sum(ref.values()) == 1+F(2**B, D)
    # Compare signed difference, keeping the original path in every key.
    diff = plus(actual, ref, -1)
    windows = 0
    for j in range(-d, m+1):
        start = max(0, j)
        stop = min(m+1, j+d)
        assert not records(diff, start, stop-start, max(0, -j))
        windows += 1
    return B, windows, ref


def check():
    for m, d in [(2, 2), (2, 3)]:
        M = 2**20
        ref = build(m, 1, d, M)
        for s in range(2, 2**m):
            assert build(m, s, d, M) == ref
        for bit in (0, 1):
            pieces = [u for u in product(range(2), repeat=d+1) if sum(u) % 2 == bit]
            for missing in range(d+1):
                assert len({x[:missing]+x[missing+1:] for x in pieces}) == 2**d
        print("m", m, "window", d, "seed length", ref[0],
              "window comparisons", ref[1]*(2**m-1), flush=True)


if __name__ == "__main__":
    check()
