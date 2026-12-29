"""Exact finite controls for the two ways of averaging the same unary test.

Four rows, using both singleton blocks and the stronger two-row correction.
Only the equalities of the synthetic example in order.md are tested.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import factorial

rows = tuple(range(4))
names = tuple(range(8))
orders = tuple((0,)+p for p in permutations(rows[1:]))
live = (0, 2, 4, 7)
dead = (1, 3, 5, 6)


def sign(lam, x):
    return 1 - 2*((lam & x).bit_count() % 2)


@cache
def weight(j, future):
    # Gram in the order {0, future}, with duplicates removed.
    if not future:
        return (Q(1, 4),)*4
    t = Q(sum(sign(future, e) for e in dead), 4)
    z = sign(future, live[j])
    w = tuple(((1-t*z)+(z-t)*sign(future, e))/(4*(1-t*t)) for e in dead)
    assert sum(w) == 1 and sum(a*sign(future, e) for a, e in zip(w, dead)) == z
    return w


@cache
def factor(j, l, future):
    return sign(l, live[j])-sum(a*sign(l, e) for a, e in zip(weight(j, future), dead))


@cache
def kernel(j, k, width):
    # Invert (4) for one pair. j is entered earlier in the order.
    coeff = {(l, r): factor(j, l, r if width == 2 else 0)*factor(k, r, 0)
             for l, r in product(names, repeat=2)}
    out = {}
    for x, y in product(names, repeat=2):
        m = sum(sign(l, x)*sign(r, y)*v for (l, r), v in coeff.items())/64
        if m:
            out[x, y] = m
            assert x in dead or (x == live[j] and (y in dead or y == live[k]))
    assert out[live[j], live[k]] == 1 and sum(out.values()) == 0
    return out


def cycle(order, beta):
    pairs = zip(order, order[1:]+order[:1])
    return {a: beta[b] for a, b in pairs}


def corrected(order, beta, width):
    nxt = cycle(order, beta)
    ids = [tuple(i for i in order if i//2 == b) for b in (0, 1)]
    blocks = [kernel(nxt[a], nxt[b], width) for a, b in ids]
    law = {}
    for (x, w), (y, u) in product(blocks[0].items(), blocks[1].items()):
        desc = [None]*4
        for (i, j), (s, t) in zip(ids, (x, y)):
            desc[i], desc[j] = s, t
        law[tuple(desc)] = w*u
        change = next((i for i in order if desc[i] != live[nxt[i]]), None)
        if change is not None:
            assert desc[change] in dead
    return law


@cache
def classify(beta, x):
    # After elimination of C positions, each A position is either forced
    # to zero or equal to a single A position. Exhaust the 16 possible tails.
    target = [beta.index(live.index(z)) if z in live else 4 for z in x]
    tails = [t for t in range(16)
             if all(((t >> i) ^ (t >> target[i])) & 1 == 0 for i in rows)]
    if tails == [0, 15]:
        return 0  # one red sink
    assert tails and not any(t & 1 for t in tails)
    return len(tails)  # blue, possibly with additional components


def conditional(beta, width):
    mu = Counter()
    raw_costs = []
    for order in orders:
        law = corrected(order, beta, width)
        raw_costs.append(sum(map(abs, law.values())))
        mu.update(law)
    signed = {x: v/6 for x, v in mu.items() if v}
    red = sum(w for x, w in signed.items() if not classify(beta, x))
    assert red == 1 and sum(signed.values()) == 0
    norm2 = sum(w*w for w in signed.values())
    assert norm2*factorial(3) <= 4**4
    tv = sum(map(abs, signed.values()))
    assert tv**2 <= 8**4*norm2 and tv <= sum(raw_costs)/6
    # Adversarial perturbations attain exactly the loss charged in the proof.
    eta = Q(1, 100)
    perturbed = sum(w*(int(not classify(beta, x))-eta*(1 if w > 0 else -1))
                    for x, w in signed.items())
    assert perturbed == 1-eta*tv
    return tv, sum(raw_costs)/6, norm2, set(classify(beta, x) for x in signed)


def relays():
    # Count triples by relay bijections and order, without assuming independence.
    count = Counter()
    for a, pi, sigma in product(orders, permutations(rows), permutations(rows)):
        second = tuple(sigma[pi.index(j)] for j in rows)
        third = tuple(a[(sigma.index(j)+1) % 4] for j in rows)
        dest = tuple(third[second[j]] for j in rows)
        beta = tuple(dest.index(i) for i in rows)
        assert all(cycle(a, beta)[a[i]] == pi[i] for i in rows)
        count[a, second, third] += 1
    assert len(count) == 6*24**2 and set(count.values()) == {1}
    print("joint order and relay cells", len(count))


if __name__ == "__main__":
    relays()
    for width in (1, 2):
        out = [conditional(beta, width) for beta in permutations(rows)]
        tv, before, energy, kinds = zip(*out)
        print("block width", width, "conditional TV", str(min(tv)), str(max(tv)),
              "before", str(max(before)), "max squared norm", str(max(energy)),
              "blue tail counts", sorted(set.union(*kinds)-{0}))
