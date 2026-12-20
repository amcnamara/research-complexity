"""Finite-order repeated suffix observations. Exact rational binary controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
from random import Random


def add(out, p, w):
    if w:
        out[p] = out.get(p, F(0)) + w
        if not out[p]:
            del out[p]


def plus(a, b, scale=1):
    out = dict(a)
    for p, w in b.items():
        add(out, p, scale*w)
    return out


def child(a):
    out = {}
    for p, w in a.items():
        for v in (p[:len(p)//2], p[len(p)//2:]):
            mass = sum(v)
            if mass:
                add(out, tuple(x/mass for x in v), w*mass)
    return out


def tensor(a, r):
    out = {}
    for p, w in a.items():
        live = [i for i, x in enumerate(p) if x]
        for z in combinations_with_replacement(live, r):
            add(out, z, w*prod(p[i] for i in z))
    return out


def rows(bits, index, M):
    k = 2**bits
    for b in [-1, 1, 0]:
        xs = []
        for x in range(k):
            s = (-1)**((index & x).bit_count())
            gate = F(1+b*s, M)
            xs.extend([(1-gate)/k, gate/k])
        yield tuple(xs)


def correction(bits, index, M, r):
    left, right, base = rows(bits, index, M)
    v, envelope = {}, {}
    bound = F(2**r, M**2*(2**bits)**r)
    k = len(base)
    # All permutations of a multiset give the same signed mixing measure.
    for ys in combinations_with_replacement(range(k), r):
        coeff = prod(base[i] for i in ys)
        coeff -= (prod(left[i] for i in ys)+prod(right[i] for i in ys))/2
        assert abs(coeff) <= bound
        mult = factorial(r)//prod(factorial(ys.count(i)) for i in set(ys))
        for l in range(1, r+1):
            a = F((-1)**(r-l)*mult*l**r, factorial(r))
            for sub in combinations(ys, l):
                p = tuple(F(sub.count(i), l) for i in range(k))
                add(v, p, a*coeff)
                add(envelope, p, abs(a)*bound)
    assert not tensor(v, 1) and sum(v.values()) == 0
    assert tensor(v, r) == tensor({left: F(-1, 2), right: F(-1, 2), base: F(1)}, r)
    return v, envelope


def lift(a, depth, r, positive=False):
    out = {}
    weights = [F((-1)**(j-1)*r*comb(r, j), j) for j in range(1, r+1)]
    weights.insert(0, -sum(weights))
    for i in range(r+1):
        assert sum(w*F(j, r)**i for j, w in enumerate(weights)) == int(i == 1)
    for p, w in a.items():
        n = len(p)*2**depth
        for j, coef in enumerate(weights):
            q = [F(0)]*n
            t = F(j, r)
            q[:len(p)] = [t*z for z in p]
            q[len(p)] = 1-t
            add(out, tuple(q), w*(abs(coef) if positive else coef))
    if not positive:
        tmp = out
        for _ in range(depth):
            assert not tensor(tmp, r)
            tmp = child(tmp)
        assert tmp == a
    return out


def build(m, index, M, r):
    shifts, covers = {}, {}
    for j in range(m+1):
        v, e = correction(m-j, index, M, r)
        if j:
            shifts = plus(shifts, lift(plus(v, child(prev), -1), j, r))
            covers = plus(covers, lift(plus(e, child(old)), j, r, positive=True))
        else:
            shifts, covers = v, e
        prev, old = v, e
    bad = plus(covers, shifts)
    assert min(bad.values()) > 0 and sum(bad.values()) == sum(covers.values())
    den = 2*(M*2**m)**r*factorial(r)**3
    counts = {p: w*den for p, w in bad.items()}
    assert all(z.denominator == 1 for z in counts.values())
    total = int(sum(counts.values()))
    length = (total-1).bit_length()
    padded = 2**length
    mass = F(padded, den)
    assert mass < 2*sum(covers.values())
    pad = (F(1),)+(F(0),)*(2**(m+1)-1)
    add(bad, pad, F(padded-total, den))
    add(covers, pad, F(padded-total, den))
    left, right, base = rows(m, index, M)
    actual = plus(bad, {left: F(1, 2), right: F(1, 2)})
    standard = plus(covers, {base: F(1)})
    assert sum(actual.values()) == 1+mass
    # Check all later cuts by actual conditioning, independent of the proof.
    for _ in range(m+1):
        assert tensor(actual, r) == tensor(standard, r)
        actual, standard = child(actual), child(standard)
    return length, mass/(1+mass), covers


def recover(samples, m):
    # Samples are the input x and observed bit encoding the common row sign,
    # filtered to flag zero (common) and terminal letter one.
    basis = {}
    for x, b in samples:
        while x:
            h = x.bit_length()-1
            if h not in basis:
                basis[h] = (x, b)
                break
            y, c = basis[h]
            x, b = x ^ y, b ^ c
        if not x:
            assert not b
    if len(basis) < m:
        return None
    out = 0
    for i in range(m):
        x, b = basis[i]
        out |= (b ^ ((x & out).bit_count() % 2)) << i
    return out


def check():
    for m, r in [(2, 2), (2, 3), (2, 4), (3, 2)]:
        M = 2**14
        ref = build(m, 1, M, r)
        for index in range(2, 2**m):
            assert build(m, index, M, r) == ref
        print("bits", m, "observations", r, "splits", 2**m-1,
              "seed bits", ref[0], "exceptional", float(ref[1]))
    rng = Random(28)
    for m in (3, 8, 16, 32):
        for _ in range(25):
            index = rng.randrange(1, 2**m)
            # Exact conditional sampling given a common row and gate hit.
            inputs = [rng.randrange(2**m) for _ in range(m+20)]
            data = [(x, (x & index).bit_count() % 2) for x in inputs]
            assert recover(data, m) == index
    print("100 conditional recovery trials passed")


if __name__ == "__main__":
    check()
