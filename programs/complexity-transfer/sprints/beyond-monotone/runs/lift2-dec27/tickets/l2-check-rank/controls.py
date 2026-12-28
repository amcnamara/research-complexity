"""Finite checks of rank-test hypotheses, pairing and fragment bookkeeping."""

from collections import Counter
from itertools import combinations
from math import comb


def sample_laws():
    # All odd columns in dimension four. The fourth leg completes a
    # parallelogram. Two shared addends can cause a four-column equation.
    cols = tuple(range(1, 16, 2))
    words = []
    for z in range(16):
        a, b, c, d = [(z >> i) & 1 for i in range(4)]
        base = [a, a ^ b]
        base += [x ^ c for x in base]
        base += [x ^ d for x in base]
        assert base == [(z & v).bit_count() % 2 for v in cols]
        words.append(tuple(base))
    assert len(set(words)) == 16
    assert min(map(sum, words[1:])) == 4
    assert max(map(sum, words)) == 8  # This toy fails the extra upper weight test.
    for j in (1, 2, 3):
        for J in combinations(range(8), j):
            counts = Counter(tuple(y[i] for i in J) for y in words)
            assert len(counts) == 2**j and set(counts.values()) == {2**(4-j)}
    # Four positions need not be independent despite the three-bit tests.
    assert all(sum(y[:4]) % 2 == 0 for y in words)
    assert sum(not any(y[:4]) for y in words) == 2  # would be 1
    assert sum(y[0] == 0 for y in words[1:]) == 7   # 7/15, not 1/2
    # Invertible row addition preserves all relations on labelled columns.
    def change(v):
        return v ^ (((v >> 1) & 1) << 2)

    def relations(columns):
        bad = set()
        for mask in range(1, 2**len(columns)):
            value = 0
            for i, v in enumerate(columns):
                if mask >> i & 1:
                    value ^= v
            if not value:
                bad.add(mask)
        return bad

    for columns, least in [(cols, 4), (cols + (0,), 1), (cols + (1,), 2)]:
        rel = relations(columns)
        assert min(map(int.bit_count, rel)) == least
        assert rel == relations(tuple(map(change, columns)))
    # Sparse unit outputs can have many columns but a single rare row.
    sparse = (1, 2, 4, 8, 8, 8, 8, 8)
    assert min(sum((v & z).bit_count() % 2 for v in sparse) for z in range(1,16)) == 1
    print("shortest relations original, zero, repeated", 4, 1, 2)
    print("first-bit zero masses including and excluding zero", "8/16", "7/15")


def pairing():
    # Count walks by Hamming weight. Each draw toggles one of b positions.
    checks = 0
    for b in [256, 512, 768, 1024, 2048]:
        t = b // 256
        counts = [1]
        for steps in range(1, 32*t+1):
            fresh = [0]*(len(counts)+1)
            for k, old in enumerate(counts):
                fresh[k+1] += old*(b-k)
                if k:
                    fresh[k-1] += old*k
            counts = fresh
            if steps % 16:
                continue
            assert sum(counts) == b**steps
            # Probability of one particular parity vector, not of its weight.
            assert all(a <= counts[0]*comb(b,k) for k,a in enumerate(counts))
            if steps <= 16*t:
                assert counts[0] <= (steps*b)**(steps//2)
            if steps >= 16*t:
                assert counts[0]*2**(b//8) <= b**steps
            checks += 1
    print("even-walk tests including the support cutoff", checks)


def fragments():
    # Check the recovery map on every family of nonempty terms of
    # width at most two on four points. A fixed lexicographic tie break
    # suffices. Also check all possible canonical choices inside Z.
    terms = [u for u in range(1, 16) if u.bit_count() <= 2]
    trials = 0
    for code in range(1, 2**len(terms)):
        family = [u for j, u in enumerate(terms) if code >> j & 1]
        for w in range(16):
            for d in family:
                eligible = [u for u in family if not u & ~(w | d)]
                s = min(eligible, key=lambda u: ((u & ~w).bit_count(), u))
                a = s & ~w
                z = w | a
                assert not a & ~d and z & ~a == w
                assert all(u & ~w == a for u in family if not u & ~z)
                trials += 1
    # Retain half the selected bits of a product sample with density 1/128.
    # Single-site weights for absent, non-red and red are 254, 1 and 1.
    for red in range(16):
        extensions = {u: 254**(4-u.bit_count()) for u in range(16)
                      if u & red == red}
        assert sum(extensions.values()) == 255**(4-red.bit_count())
        for j in range(4):
            if red >> j & 1:
                continue
            assert 255*sum(v for u,v in extensions.items() if u >> j & 1) == sum(extensions.values())
    print("fragment inversions, red conditionings", trials, 16)


def cancellations():
    # Stress both coefficient cancellations on a cube small enough to
    # enumerate. Shrink the degree cutoff to make truncation active.
    n = 4
    cube = range(1 << n)
    first = second = wrong = 0
    for width, cutoff in [(1, 2), (2, 2), (2, 3)]:
        for x in cube:
            for y in cube:
                for core in cube:
                    if core & ~x or core.bit_count() > width:
                        continue
                    # Each coefficient contribution scaled by 127**n.
                    coeff = []
                    for s in cube:
                        sign = (-1)**((s & (x ^ y)).bit_count())
                        exp = n + (s & core).bit_count() - (s & ~y).bit_count()
                        coeff.append(sign * 127**exp)
                    if core & ~y:
                        assert sum(coeff[s] for s in cube
                                   if (s & ~core).bit_count() <= cutoff) == 0
                        first += 1
                        if sum(coeff[s] for s in cube if s.bit_count() <= cutoff):
                            wrong += 1
                    for witness in cube:
                        if witness & ~y or not witness & ~x or witness.bit_count() > width:
                            continue
                        assert sum(coeff[s] for s in cube
                                   if (s & ~core).bit_count() <= cutoff
                                   and (s & ~witness).bit_count() <= cutoff-width) == 0
                        second += 1
    assert wrong > 0
    print("core cancellations, witness cancellations, faulty global cutoffs", first, second, wrong)


def sizes():
    tested = 0
    for i in (1, 2, 7, 31, 64, 65, 80, 100, 127, 256, 511, 1024):
        for w in (2**i-1, 2**i, 2**i+1):
            if w < 2:
                continue
            L = (w-1).bit_length()
            r = 2**17*w*L
            p = 2**50*w*r
            b = 64*r
            volume = b
            stages = 0
            while b < p:
                assert b % 256 == 0
                b = min(2*b, p)
                volume += b
                stages += 1
            assert stages == 44+L and volume < 3*p
            if L >= 64:
                assert (p+1).bit_length() <= 4*L
                assert 404*w*4*L <= r // 64
            k = 2*w
            draws = 0
            while k:
                draws += (80*w+k-1)//k
                k //= 2
            assert draws <= 162*w
            assert 256*draws*2**14 < 2**42*w
            assert 118*2*w+1-317*w <= -4*w-1
            assert r >= 2*w
            tested += 1
    print("ceiling and margin tests", tested)


if __name__ == "__main__":
    sample_laws()
    pairing()
    fragments()
    cancellations()
    sizes()
