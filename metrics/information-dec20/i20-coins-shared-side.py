"""Exact controls for a shared observation and an external seed."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, lcm, prod


def lists():
    # Finite replay with a deterministic table of high and low row errors.
    cases = 0
    for n in range(2, 8):
        orders = list(permutations(range(n)))
        for k in range(1, n):
            words = [w for w in product(range(2), repeat=n) if sum(w) == k]
            errors = {x: F(1, 2) if i == 0 else F(1, 4*len(words))
                      for i, x in enumerate(words)}
            # Type probability under its own product prior.
            assert comb(n, k)*F(k, n)**k*F(n-k, n)**(n-k) >= F(1, (n+1)**2)
            avg = sum(errors.values())/len(words)
            for x in words:
                seen = Counter(tuple(x[i] for i in order) for order in orders)
                assert set(seen) == set(words)
                assert set(seen.values()) == {factorial(k)*factorial(n-k)}
                frac = F(sum(v for y, v in seen.items() if errors[y] > F(1, 3)),
                         factorial(n))
                assert frac <= 3*avg
                assert len(words)*frac**2 < 1
                cases += 1
            # A reversal after the identity moves the bad row in this example.
            assert all(min(errors[x], errors[x[::-1]]) <= F(1, 3) for x in words)
    return cases


def coin(p, x):
    return p if x else 1-p


def credit():
    cases = 0
    for t in (F(1, 3), F(1, 2)):
        for rare in (F(0), F(1, 4), F(1, 2)):
            for variant in range(4):
                # Columns X Y D U Z. D is generated from Y alone.
                law = {}
                for x, y, d, u, z in product(range(2), repeat=5):
                    w = coin(t, x)*coin(F(1+x, 3), y)
                    w *= coin(rare if y or variant % 2 else F(1, 2), d)
                    w *= coin(F((x+y+d+variant) % 3, 2), u)
                    w *= coin(F((y+2*d+u+variant) % 3, 2), z)
                    if w:
                        law[x, y, d, u, z] = w
                assert sum(law.values()) == 1
                multiple = lcm(*(p.denominator for p in law.values()))

                def h(idx):
                    # Return 2^(multiple*H) without evaluating any logs.
                    weights = Counter()
                    for word, p in law.items():
                        weights[tuple(word[int(i)] for i in idx)] += p
                    return prod((1/p)**int(multiple*p) for p in weights.values())

                a = h("01")*h("123")/(h("1")*h("0123"))
                ap = h("012")*h("123")/(h("12")*h("0123"))
                b = h("04")*h("123")/(h("1")*h("01234"))
                bp = h("04")*h("123")/(h("12")*h("01234"))
                assert a == ap and b == bp*h("12")/h("1")
                assert b/a == h("04")/h("01")/(h("1234")/h("123"))
                cases += 1
    return cases


def tagged():
    # d=17. Probabilities 8/16 blank, 1/16 reveal, 7/16 W.
    # Blank yes probability c/128 and reveal probability (9s-c)/16.
    cases = 0
    for event in range(1 << 17):
        k = event.bit_count()
        c = max(0, 9*min(16, k)-16)
        assert 0 <= c <= 128
        for x in range(17):
            s = k-((event >> x) & 1)
            reveal = 9*s-c
            assert 0 <= reveal <= 16
            assert c+reveal+7*s == 16*s
            cases += 1
    # Uniform different row both on a blank and for the W tag.
    for d in (3, 4, 17):
        for x in range(d):
            for z in range(d):
                assert F(1, d) == (1-F(1, d))/(d-1)
                w = sum(F(w == z, d-1) for w in range(d) if x != w)
                assert w == F(x != z, d-1)
    # Seed at d=17 is 7 log_2(7)/16 - 1/2. The erroneous full credit
    # further subtracts 7/4. The public-tag branch bound uses q=15/16.
    assert 2**196512 < 7**70000 < 2**196528
    assert F(7283, 10000) < F(7, 4)
    # At p=2/5 the information is log2(5/4). For the type-dependent
    # alternative, h(1/20) is below capacity and h(19/40) below one.
    assert F(5**5, 4**4 * 2**2) == F(5, 4)**5
    assert F(20**20, 19**19) < F(5, 4)**20
    assert 40**40 < 2**40 * 19**19 * 21**21
    assert F(17, 16)**15 < F(3, 2)**8
    assert F(170, 3)**15 > 2**80 * F(3, 2)**8
    assert max(k*(17-k) for k in range(18)) == 72
    return cases


if __name__ == "__main__":
    print("Type/permutation cases:", lists())
    print("Exact entropy identities across laws:", credit())
    print("Tagged event rows:", tagged())
