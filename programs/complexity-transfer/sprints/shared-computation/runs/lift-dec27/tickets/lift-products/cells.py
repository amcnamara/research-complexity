"""Finite exact checks of ternary cell maps, weights, and projection identities."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

STAR = 2
ABC = (0, 1, STAR)


def check_membership():
    passing = 0
    for x, y in product(range(3), repeat=2):
        alice, bob = (1, 3, 2)[x], (2, 3, 1)[y]
        good = (alice & bob).bit_count() == 1
        assert good == (x != y)
        if good:
            passing += 1
            value = (alice & bob) >> 1
            assert value == int(x > y)
            for charge in range(2):
                other = ((alice & bob) >> (1-charge)) & 1
                assert other == value ^ charge
    print("comparison pairs 9, passing", passing)


def cube(k, rows):
    def change(a, j, b):
        return a[:j] + (b,) + a[j+1:]

    edges = [(j, tuple(change(a, j, b) for b in range(2)))
             for j in range(k) for a in product(range(2), repeat=k) if a[j] == 0]

    def weights(e, f):
        # Include all terms before simplifying, even incompatible inputs.
        _, ends = e
        j, other = f
        coeff = Counter()
        for x, sign in zip(ends, (-1, 1)):
            for y in other:
                if x == y:
                    coeff[y] += sign
                    coeff[change(y, j, STAR)] -= sign
        return coeff

    def logical(e, b):
        j, (x, _) = e
        if b[j] == STAR or any(b[i] not in (STAR, a)
                               for i, a in enumerate(x) if i != j):
            return None
        return (sum(x) + b[j]) % 2

    all_rows = list(product(edges, repeat=rows))
    for src, dst in product(all_rows, repeat=2):
        # Weight the full tensor. Projection to logical assignments checks
        # cancellation for arbitrary functions of the logical bits.
        coeff = Counter()
        for terms in product(*(weights(e, f).items() for e, f in zip(src, dst))):
            word, scale = [], 1
            for b, v in terms:
                word.append(b)
                scale *= v
            coeff[tuple(word)] += scale
        projected = Counter()
        for b, scale in coeff.items():
            if scale:
                z = tuple(logical(e, a) for e, a in zip(src, b))
                assert None not in z
                projected[z] += scale
        offset = sum(sum(e[1][0]) for e in src)
        for z in product(range(2), repeat=rows):
            expected = (-1)**(offset + rows - sum(z)) if src == dst else 0
            assert projected[z] == expected
    print("cube k rows entries", k, rows, len(all_rows)**2)


def projection():
    # Exhaust every support function on two ternary cells. Scale probabilities
    # to integers. This checks the one-block estimate, not the asymptotic
    # selector count or the multi-block exceptional cover.
    total = 0
    for p in (Q(1, 4), Q(1, 16)):
        nu = (p/2, p/2, 1-p)
        constant = sum(1/u-1 for u in nu)/(1-p)**2
        for mask in range(1 << 9):
            def f(a, b):
                return (mask >> (a*3+b)) & 1
            mean = sum(nu[a]*nu[b]*f(a, b) for a, b in product(ABC, repeat=2))
            variance = mean - mean**2
            penalty = Q(0)
            average = Q(0)
            for j, other in product(range(2), repeat=2):
                def value(b, a):
                    return f(b, a) if j == 0 else f(a, b)
                F = [p*value(b, other)+(1-p)*value(b, STAR) for b in ABC]
                A = sum(nu[b]*F[b] for b in ABC)
                if min(F) == 0:
                    penalty += A**2/2
                average += A**2/4
            assert penalty <= constant*variance
            assert average <= mean**2 + p*variance
            total += 1
    print("projection supports with weights", total)


def bridge():
    # A small instance of the factorization. These probabilities need not
    # be the asymptotic entropy parameters.
    p, r, eps, active = Q(1, 16), Q(1, 16), Q(1, 16), Q(1, 4)
    joint = Counter()
    for b in ABC:
        joint[("exposed", b), b, ("force", b)] += active*(1-p if b == STAR else p/2)
    for a in range(2):
        for b in (a, STAR):
            v = (1-active)/2*(p if b == a else 1-p)
            joint[("passive", a), b, ("force", b)] += v*eps
            flex = 1 if b == a else r
            joint[("passive", a), b, ("flex", a)] += v*(1-eps)*flex
            joint[("passive", a), b, ("force", STAR)] += v*(1-eps)*(1-flex)
    assert sum(joint.values()) == 1
    for y in ABC:
        assert sum(v for (a, b, w), v in joint.items() if b == y) == (
            1-p if y == STAR else p/2)
    for w in {w for a, b, w in joint}:
        pairs = [(a, b) for (a, b, c), v in joint.items() if c == w and v]
        assert min(len(set(t)) for t in zip(*pairs)) == 1
    print("bridge masses and conditional independence checked")


if __name__ == "__main__":
    check_membership()
    for k, rows in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        cube(k, rows)
    projection()
    bridge()
