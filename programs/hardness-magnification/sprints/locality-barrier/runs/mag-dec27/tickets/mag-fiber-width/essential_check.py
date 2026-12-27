"""Small tests for the indispensability witnesses in essential.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, e, log, log2
from random import Random


def local():
    checks = 0
    for h in range(1, 16):
        spaces = {tuple(sorted((0, a, b, a ^ b)))
                  for a, b in combinations(range(1, 16), 2) if h not in (a, b, a ^ b)}
        pivot = h.bit_length()-1
        for kernel, delta, value in product(spaces, range(16), range(4)):
            fine = delta in (0, h)
            coarse = value if delta in kernel else 0
            special = value == 0
            aux = special and ((delta >> pivot) & 1)
            reject = fine and bool(coarse or (special and not aux))
            assert reject == (delta == 0)
            checks += 1
        for delta in set(range(1, 16)) - {h}:
            assert sum(delta in k for k in spaces)*14 == 3*len(spaces)
    print("local special cases", checks)


def tiny():
    # Four four-bit words, two special pairs and two dense two-bit flags.
    # Test actual one-coordinate output witnesses. The asymptotic distance
    # and probability bounds are not assumed at these sizes.
    rng = Random(81021)
    pairs = list(combinations(range(4), 2))
    pairs[1], pairs[-1] = pairs[-1], pairs[1]
    for seed in range(4):
        directions = [rng.sample(range(1, 16), 2) for _ in pairs]
        kernels = []
        for h, _ in directions[:2]:
            a, b = next((a, b) for a, b in combinations(range(1, 16), 2)
                        if h not in (a, b, a ^ b))
            kernels.append((0, a, b, a ^ b))
        biases = [rng.randrange(4) for _ in range(2)]
        tables = [rng.sample(range(4), 4) for _ in range(4)]
        # Any permutation on two bits is affine.
        collisions = set()
        successes = []
        for data in product(range(16), repeat=4):
            dense = [biases[0], biases[1]]
            for i, v in enumerate(data):
                dense[0] ^= tables[i][v & 3]
                dense[1] ^= tables[i][v >> 2]
            code = []
            reject = False
            for i, (j, k) in enumerate(pairs):
                d = data[j] ^ data[k]
                h, l = directions[i]
                f = d in (0, h)
                if i < 2:
                    c = dense[i] == 0
                    aux = int(c) * ((d >> (h.bit_length()-1)) & 1)
                    coarse = dense[i] if d in kernels[i] else 0
                    code.extend((c, f, aux, coarse))
                    reject |= f and bool(coarse or (c and not aux))
                else:
                    g = d in (0, l)
                    code.extend((f, g))
                    reject |= f and g
            if len(set(data)) < 4:
                assert reject
                collisions.add(tuple(code))
            else:
                assert not reject
                if sum(x == 0 for x in dense) < 1:
                    successes.append(code)
        witnesses = [0, 0]
        for code in successes:
            assert tuple(code) not in collisions
            for i in range(2):
                alt = code.copy()
                alt[4*i] = not alt[4*i]
                if tuple(alt) in collisions:
                    witnesses[i] += 1
        assert min(witnesses) > 0
        print("tiny seed", seed, "successes", len(successes),
              "one-coordinate collision witnesses", witnesses)


def ledger(w):
    m, b = 1 << w, 2*w
    P, M = m*(m-1)//2, 1 << (3*w//2)
    Q, a = m*m, 3*w//2-2*ceil(log2(w))
    L, t = w**3, w**3//8
    assert M < P and 2 <= a <= b-2
    assert w-6 + 3*w*m//64 + m - b*m//16 < 0
    assert t + 1 + L <= m//64 and 7*m//8+2 < 15*m//16
    assert 2*(t+6*w)+m//8+2 < m
    assert (2*(w//4))*(m//(32*(b-1))+1) <= m//64
    assert (2*w+a+2)*6*w + (3*w//2+2)*t <= w**4
    assert 6*w*log2(3*e/(6*w)) < -3*w-1
    assert t*log2(4*e*w*w/t) < -3*w-1
    # The omitted tail is < 1/16 times the independent probability,
    # so any one- or two-word cylinder inflates by at most 17/15.
    assert L*log(4*e*w*w/L) + 8*w*w < -log(16)
    assert 5/8 * 17/15 < 1
    p = F(1, 1 << a)
    other = (p + F(5*M, Q) + 2*m*(F(3, Q) + p) +
             (1+F(5*P, Q))/(6*w) + F(4*w*w, t))
    assert other < F(1, 6)
    print("w", w, "additional bad probability at most", round(float(other), 6))


if __name__ == "__main__":
    local()
    tiny()
    for w in (256, 512, 1024, 2048):
        ledger(w)
