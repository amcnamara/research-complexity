"""Compare the two maps in lift.md on formal F2 polynomials."""
from itertools import product
from random import Random
from math import comb
from radix import mul, toggle


def binary(e, width):
    return tuple((a >> i) & 1 for a in e for i in range(width))


def numeric(word, width):
    assert len(word) % width == 0
    return tuple(sum(word[j+i] << i for i in range(width))
                 for j in range(0, len(word), width))


def shifted(S, w):
    assert all((a+1) % w != 0 for a in S)
    return frozenset(a+1 for a in S)


def pair(e, w):
    T = frozenset(i for i, x in enumerate(e) if x == 2)
    C = set()
    for i, x in enumerate(e):
        if x + int(i-1 in C) >= 2:
            assert (i+1) % w
            C.add(i)
    return T, frozenset(C)


def extract(F, ones, zeros, power):
    # Scale all requested letters by one formal z, take the top layer at z.
    out = set()
    for a in F:
        if not any(a[i] for i in zeros) and sum(a[i] for i in ones) == power*len(ones):
            toggle(out, tuple(0 if i in ones else x for i, x in enumerate(a)))
    return out


def attach(F, S, p):
    return {tuple(x+p*(i in S) for i, x in enumerate(e)) for e in F}


def by_profiles(F, w, profiles):
    exact = {}
    for T in sorted({T for T, _ in profiles}, key=len, reverse=True):
        piece = extract(F, T, set(), 2)
        for U, known in exact.items():
            if U > T:
                piece ^= attach(known, U-T, 2)
        assert all(max(e) <= 1 for e in piece)
        exact[T] = piece
    out = set()
    for T, C in profiles:
        I = shifted(C, w)
        assert C-T <= I
        rest = extract(exact[T], C-T, I-(T | C), 1)
        out ^= attach(rest, (I & T) | (I - (T | C)), 1)
    return out


def hasse(F, w, limit):
    out = set()
    if not F:
        return out
    n = len(next(iter(F)))
    letters = set(i for e in F for i, a in enumerate(e) if a)
    for a in product(*((0, 1, 2) if i in letters else (0,) for i in range(n))):
        if sum(j > 0 for j in a) > limit:
            continue
        if any(j == 1 and (i % w == 0 or not a[i-1]) for i, j in enumerate(a)):
            continue
        part = {tuple(x-y for x, y in zip(e, a)) for e in F
                if all(comb(x, y) % 2 for x, y in zip(e, a))}
        for i, order in enumerate(a):
            if order and a[i+1] != 1:
                part = attach(part, {i+1}, 1) ^ attach(part, {i}, 2)
        out ^= part
    return out


def check(F, w, derivatives=True):
    profiles = {pair(e, w) for e in F}
    c = max((len(C) for _, C in profiles), default=0)
    target = set()
    for e in F:
        toggle(target, binary(numeric(e, w), w))
    assert by_profiles(F, w, profiles) == target
    if derivatives:
        assert hasse(F, w, c) == target
    return target


if __name__ == "__main__":
    for w in range(2, 8):
        for e in product(range(3), repeat=w-1):
            check({e+(0,)}, w)
    print("single-line monomials", sum(3**i for i in range(1, 7)))
    rng = Random(364)
    cancelled = 0
    for w in (3, 4):
        for _ in range(100):
            def draw():
                return {tuple(rng.randrange(2**(w-1)) for _ in range(2))
                        for _ in range(rng.randrange(1, 7))}
            A = draw()
            B = A if rng.randrange(3) == 0 else draw()
            F = mul({binary(a, w) for a in A}, {binary(b, w) for b in B})
            actual = check(F, w)
            assert actual == {binary(e, w) for e in mul(A, B)}
            cancelled += len(actual) < len(F)
    print("two-line products", 200, "with extra cancellation", cancelled)
    # x^2 and the label for the next digit coalesce only after resolution.
    assert check({(2, 0, 0), (0, 1, 0)}, 3) == set()
    for j in (1, 2, 20, 400):
        e = (2,)+(1,)*(j-1)+(0,)
        assert check({e}, j+1, False) == {(0,)*j+(1,)}
    print("delayed cancellation and long runs passed")
