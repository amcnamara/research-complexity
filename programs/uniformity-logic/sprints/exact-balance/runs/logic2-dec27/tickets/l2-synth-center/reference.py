"""Exact arithmetic on small supplied populations, with no machine search."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def calibrated():
    tests = 0
    for k in (1, 2, 4, 8, 16):
        for z, c, w, d in product(range(k+1), repeat=4):
            a = [h <= k+z-c for h in range(1, 2*k+1)]
            b = [h <= k+w-d for h in range(1, 2*k+1)]
            assert 2*sum(a)-2*k == 2*(z-c)
            assert sum(bit and not ref for bit, ref in zip(a, b)) == max(0, z-c-w+d)
            tests += 1
    return tests


def gates():
    tests = 0
    bits = list(product(range(2), repeat=2))
    for M in range(5):
        for pairs in product(bits, repeat=M):
            # O denotes the unqualified overflow and H the reference event.
            g = 1
            for o, h in pairs:
                g *= 1-o+o*h
            assert g == int(not any(o and not h for o, h in pairs))
            for event, more, ref in product(range(2), repeat=3):
                signed = g*(event-event*more)*(1-ref)
                assert signed == int(g and event and not more and not ref)
                tests += 1
    return tests


def conditional(sequences, refs):
    # A calibrated event is evaluated on the same seed in all coordinates.
    n = len(sequences)
    words = len(sequences[0])
    outcomes = Counter()
    all_bits = (1 << n)-1
    for draws in product(range(words), repeat=len(refs)):
        live = all_bits
        for ref, seed in zip(refs, draws):
            if sequences[ref][seed]:
                live = 0
                break
            live &= sum(int(row[seed]) << i for i, row in enumerate(sequences))
        outcomes[live] += 1
    weights = {s: F(c, words**len(refs)) for s, c in outcomes.items()}
    for i in range(n):
        ideal = F(1)
        for j in refs:
            ideal *= F(sum(x and not y for x, y in zip(sequences[i], sequences[j])), words)
        assert sum(w for s, w in weights.items() if s >> i & 1) == ideal
    return weights


def groups():
    # Two equal-size groups with different unknown halves and one high/low pair.
    # Coordinates use the positive event for duplicated words and quota one.
    populations = [(0, 0, 1, 1)]*3+[(0, 1, 0, 1)]*3+[(0, 0, 0, 0), (1, 1, 1, 1)]
    q = [[j <= 1+2*x for x in row for j in range(1, 5)] for row in populations]
    laws = [conditional(q, s) for s in product(range(8), repeat=2)]
    trials = 0
    for b in range(1, 9):
        for M in (0, 1, 4, 16, 64, 128):
            W = T = 0
            masses = [0]*8
            for weights in laws:
                t = sum((v for mask, v in weights.items() if mask.bit_count() > b), F(0))
                g = (1-t)**M
                W += g/64
                T += g*t/64
                for mask, v in weights.items():
                    if mask.bit_count() <= b:
                        for r in range(8):
                            if mask >> r & 1:
                                masses[r] += g*v/64
            assert (M+1)*T <= 1
            assert W >= F(18, 64)  # all mixed tuples of ordinary half types survive
            assert masses[-2] == 0 and masses[-1] >= F(18, 64*16)
            trials += 1
    return len(laws), trials


def bounds():
    hits = 0
    for den in range(1, 65):
        for num in range(den+1):
            t = F(num, den)
            for m in (0, 1, 2, 4, 8, 16, 32):
                assert 1-m*t <= (1-t)**m and (m+1)*t*(1-t)**m <= 1
                hits += 1
    # Budget both walk levels, including the reference tuple and independent data.
    budgets = 0
    for d in range(1, 23):
        n = 2**d
        for k, a, J, m in product((1, 2, 8), (1, 3, 9), (1, 2, 7), (1, 4, 15)):
            inner = 1 << (4*a*J-1).bit_length()
            outer = 1 << (4*(m+1)-1).bit_length()
            if max(inner**2, k.bit_length()) > 4*n or outer**2 > 8*n or J*d > n:
                continue
            assert 2*n+k.bit_length() <= 4*n
            assert 16*n+J*d+2*n <= 32*n
            for t in {0, n-1, n//2}:
                length = 32*n+t
                assert 16*(1 << length.bit_length()) == 1024*n
                assert 3*length < 99*n
                budgets += 1
    return hits, budgets


if __name__ == "__main__":
    print("calibration and common gate", calibrated(), gates())
    print("reference laws and conditional tests", *groups())
    print("weight inequalities and length checks", *bounds())
