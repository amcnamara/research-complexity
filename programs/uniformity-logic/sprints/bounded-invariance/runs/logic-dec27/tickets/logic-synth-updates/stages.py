"""Arithmetic and order-of-choice controls, without constructing a large oracle."""
from itertools import product

from pages import L, cap, width


def stage(variant, a, exponent, coefficient):
    s = a*a//8
    bits = 3*s
    r = exponent*a
    d = r+2
    # log2(J) = 1+2r. Compare exponents rather than building the horizon.
    assert 1+3*r < bits and 3+2*r < bits
    if variant == 1:
        m, k = a, a
        R, w = r+r**3, coefficient*r**2
    elif variant == 2:
        m, k = a*a, a
        R, w = r+2*r**4, coefficient*r**2
    else:
        m, k = 1, a*a
        R, w = 0, coefficient*r**3
    assert s >= 2*d+5 and m*s*k > R+3*s+m*(w+3*s)
    # The comparison would often fail with R charged to each graph.
    return m*s*k <= m*(R+w+6*s)


def budgets():
    count = stalls = 0
    for variant in (1, 2, 3):
        for exponent, coefficient in product((1, 3, 13, 64, 512), (1, 8, 101)):
            # Sufficient sample scale for these example polynomial clocks.
            a = 2**12*coefficient*exponent**4
            for _ in range(4):
                stalls += stage(variant, a, exponent, coefficient)
                count += 1
                a *= 2
    assert stalls > 0
    print(f"budget samples {count}, fail if charging choice per graph {stalls}")


def layouts():
    for a in range(8, 513):
        T = (1 << (64*a))-2
        W = width(T)
        h = 3*(a*a//8)
        assert W == (64*a)**3//8 and (a+1)*h <= W
        assert a**2 <= W
        assert (2*a-1)*W <= cap(T)
        assert (2*a*a-1)*W <= min(T, L(T)**5)
        t = 2**a-2
        assert L(t) == a and (a*a+1)*h <= a**4
        if a >= 17:
            assert t >= a**4
    print("505 layout sizes")


def proof_choice():
    # Every proof name on a no-mark row outputs the same formula.
    # Each asks for its own position and its successor. If either is marked,
    # it gives the fallback. A high response denotes a false formula.
    total = protected = wrong_order = 0
    for K in range(3, 65):
        def target(proof, mark):
            return 'fallback' if mark in {proof, (proof+1) % K} else 'formula'
        first = next(p for p in range(K) if target(p, None) == 'formula')
        for mark in range(K):
            total += 1
            protected += target(first, mark) == 'formula'
            wrong_order += target(mark, mark) == 'formula'
        assert sum(target(first, y) == 'fallback' for y in range(K)) == 2
        assert all(target(y, y) == 'fallback' for y in range(K))
    assert wrong_order == 0
    print(f"mark trials {total}, preserved early choices {protected}, "
          f"preserved if choosing the marked position {wrong_order}")


def reservation():
    # One-bit rows with an independent mark field. No-property means the
    # data bit is 0. The yes path forces the mark in row zero only.
    K = 5
    initial = [((0,)*K, flags) for flags in product((0, 1), repeat=K)]
    allowed = [a for a in initial if a[1][0]]
    # The second predicate explicitly depends on the first stored reply.
    def tests(x):
        a = bool(x[1][0])
        b = not a or bool(x[0][0])
        c = a and not b and not x[0][1]
        return a, b, c
    assert all(tests(x) == (True, False, True) for x in allowed)
    preserved = 0
    for x in allowed:
        for index in range(2, K):
            for field in (0, 1):
                raw = [list(y) for y in x]
                raw[0][index] = 1
                raw[1][index] = field
                assert tests(raw) == tests(x)
                preserved += 1
    print(f"nested replies after untouched-row changes {preserved}")


if __name__ == '__main__':
    budgets()
    layouts()
    proof_choice()
    reservation()
