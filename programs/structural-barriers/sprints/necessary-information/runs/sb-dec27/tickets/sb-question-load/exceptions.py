"""Numerical bounds and exhaustive two-block tests for exceptions.md."""
from itertools import product
from math import log, log1p


def entropy(a):
    return -a*log(a)-(1-a)*log1p(-a)


def scales_and_table():
    count = biases = 0
    for D in (4, 8, 16, 32, 128, 1024):
        J = 1+log(D)
        scales = [1/(128*J)]
        while scales[-1] < D**4:
            scales.append(2*scales[-1])
        for a in [D**-2, 1-D**-2] + [i/256 for i in range(1, 256)]:
            if a < D**-2 or a > 1-D**-2:
                continue
            H = entropy(a)
            assert H/(1-a) <= 4*J*a
            assert H/log(1/a) <= 8*J*a
            for r in scales + [1.38*s for s in scales] + [D**2]:
                if r > D**2:
                    continue
                gain = sum(l*r/(l+r)-a*l*r/(a*l+r) for l in scales)
                assert gain >= r*log(1/a)/16
                count += 1
            if a <= 0.5:
                for k in (3, 16, 90):
                    m = int(2*k*H)
                    n = int(k*(1+log(1/a)))
                    if not m*n:
                        continue
                    v = m/(m+n)
                    assert -m*log(v)-n*log1p(-v) <= -m*log(a)-n*log1p(-a)+1e-9
                    assert -m*log(a)-n*log1p(-a) <= 10*k
                    biases += 1
    return count, biases


def two_blocks():
    # Two questions in each of two blocks. Each question may have a
    # regular incidence, an exceptional one, neither, or both.
    exact = one = wrong = 0
    for req in product(range(4), repeat=4):
        for labels in product((0, 1), repeat=2):
            val = [labels[z//2] for z in range(4)]
            forced = [z for z in range(4) if req[z]]
            regular = {z//2 for z in forced if req[z] & 1}
            # A certificate may abstain or give the correct label on
            # other questions. Omitting all such extra hits is worst.
            for table in product((0, 1), repeat=2):
                if any(table[i] != labels[i] for i in regular):
                    continue
                for z in forced:
                    answer = val[z] if req[z] & 2 else table[z//2]
                    assert answer == val[z]
                    exact += 1
                for j in (0, 1):
                    named = {i for i in regular if labels[i] == 1-j}
                    for z in forced:
                        partial = (req[z] & 2) and val[z] == 1-j
                        answer = 1-j if partial or z//2 in named else j
                        assert answer == val[z]
                        one += 1
                        # Incorrect shortcut of using an unconstrained
                        # table when the single partial rule abstains.
                        wrong += (not partial and table[z//2] != val[z])
    assert wrong
    return exact, one, wrong


def overlap():
    cases = 0
    for n in range(4, 9):
        masks = [t for t in range(2**n) if 2*t.bit_count() >= n]
        for a, b, c in product(masks, repeat=3):
            if 4*(a & b).bit_count() >= n/2 or 4*(a & c).bit_count() >= n/2:
                continue
            # Atom weight 2/n, threshold 1/4.
            assert 4*(b & c & ~a).bit_count() > n
            cases += 1
    return cases


if __name__ == "__main__":
    print("scale estimates and optimal biases", scales_and_table())
    print("both rules, one rule, unsafe table errors", two_blocks())
    print("small-overlap triples", overlap())
