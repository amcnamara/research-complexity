"""Exact controls for j20-mix-quantum-output.md. Python 3.13, standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def rank(rows):
    basis = {}
    for row in rows:
        r = list(row)
        for i in range(len(r)):
            x = r[i]
            if x == 0:
                continue
            if i not in basis:
                basis[i] = r
                break
            b = basis[i]
            r = [b[i]*a - x*c for a, c in zip(r, b)]
            g = gcd(*r)
            if g:
                r = [z//g for z in r]
    return len(basis)


def cutranks(table):
    n = len(table).bit_length()-1
    assert len(table) == 2**n
    return [rank([table[j:j+w] for j in range(0, len(table), w)])
            for w in [2**i for i in range(n+1)]]


def apply(v, bit, step):
    # Pure qubit coordinates in Gaussian integers. Ignore common sqrt(25).
    a, b, c, d = v
    if bit == (step % 2):
        return 3*a-4*c, 3*b-4*d, 4*a+3*c, 4*b+3*d
    return 3*a-4*b, 4*a+3*b, 3*c+4*d, 3*d-4*c


def branch(v, bit, step, full):
    # Hidden Z noise 1:3 after the visible choice, with changing dephasing.
    a, b, c, d = apply(v, bit, step)
    if step % 3 == 1:
        yield (2 if full else 1), (a, b, c, d)
        yield (2 if full else 3), (a, b, -c, -d)
    else:
        yield 3, (a, b, c, d)
        yield 1, (a, b, -c, -d)


def density_step(v, bit, step, full):
    # Direct propagation of four real Hermitian coordinates (aa,bb,Re ab*,Im ab*).
    u, w, s, t = v
    if bit == (step % 2):
        a, b = 9*u + 16*w - 24*s, 16*u + 9*w + 24*s
        c, d = 12*(u-w)-7*s, 25*t
    else:
        a, b = 25*u, 25*w
        c, d = -7*s-24*t, 24*s-7*t
    k = (0 if full else -2) if step % 3 == 1 else 2
    return 4*a, 4*b, k*c, k*d


start = (1, 0, 0, 0)
assert apply(apply(start, 0, 0), 0, 1) != apply(apply(start, 1, 0), 1, 1)
for full in [True, False]:
    trials = words = 0
    profiles = []
    for steps in range(1, 9):
        density = []
        for w in product(range(2), repeat=steps):
            hidden = [(1, start)]
            rho = start
            for i, bit in enumerate(w):
                hidden = [(weight*z, u) for weight, v in hidden for z, u in branch(v, bit, i, full)]
                rho = density_step(rho, bit, i, full)
            trials += len(hidden)
            direct = [sum(k*(v[j]**2+v[j+1]**2) for k, v in hidden) for j in [0, 2]]
            assert direct == list(rho[:2])
            assert sum(direct) == 100**steps
            words += 2
            density.extend(direct)
        assert sum(density) == 200**steps
        profile = cutranks(density)
        assert max(profile) <= 4
        profiles.append(profile)
    assert (4 in profiles[-1]) == (not full)
    print("qubit words", words, "refined prefixes", trials, "last ranks", profiles[-1])

# Affine signed table. Taking the absolute value too early destroys bounded rank.
for k in range(1, 7):
    n = 2**k
    t = [x-y for x, y in product(range(n), repeat=2)]
    assert max(cutranks(t)) == 2
    assert cutranks(list(map(abs, t)))[k] == n
print("absolute middle ranks", [2**i for i in range(1, 7)])

# A terminal sign changes at each odd parity, and entire records can vanish.
# Collapse to short-letter rows, normalized only for testing. Sum the additive
# conditional error once, even when many records have zero mass.
n = 16
total = F(0)
records = defaultdict(list)
for i, j in product(range(n), repeat=2):
    for mask in range(256):
        # Record 0..127 vanishes. Record 128 is tiny and can have either sign.
        mag = 0 if mask < 128 else F(1, 2**100) if mask == 128 else 1
        records[mask].append(mag*(i-j)*(-1)**mask)
mass = sum(sum(map(abs, row)) for row in records.values())
tau = F(1, 500)
for mask, row in records.items():
    rowmass = sum(map(abs, row))
    mu = F(rowmass * len(records), mass)
    pred = [F(abs(z)*len(records), mass)+tau/F(n*n) for z in row]
    err = sum(abs(p-F(abs(z)*len(records), mass)) for p,z in zip(pred, row))
    assert err <= tau*(1+mu)
    total += err/len(records)
assert total == tau
print("integrated conditional error", total, "records", len(records))
