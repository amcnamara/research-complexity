"""Finite controls for the signature, empirical-law and readout calculations."""
from itertools import combinations, product
from math import comb


def shatter():
    # On four points, exhaust all families, including the empty one.
    # Each row is the membership mask of a subset of the four points.
    count = tight = 0
    for mask in range(65536):
        rows = [i for i in range(16) if mask >> i & 1]
        cols = {mask & j for j in (0xaaaa, 0xcccc, 0xf0f0, 0xff00)}
        d = max((t.bit_count() for t in range(16)
                 if len({a & t for a in rows}) == 1 << t.bit_count()), default=0)
        dual = 0
        for i in rows:
            if len({x >> i & 1 for x in cols}) == 2:
                dual = 1
                break
        if len(cols) == 4:
            for i, j in combinations(rows, 2):
                if len({x & ((1 << i) | (1 << j)) for x in cols}) == 4:
                    dual = 2
                    break
        assert dual < 2**(d+1)
        assert len(cols) <= sum(comb(len(rows), j) for j in range(dual+1))
        count += 1
        tight += dual == 2**(d+1)-1
    return count, tight


def partitions(xs):
    if not xs:
        yield ()
        return
    for a in partitions(xs[:-1]):
        for b in range(max(a, default=-1)+2):
            yield a+(b,)


def history():
    # Observe the first bit of chunks 0, 1, 2. With stride zero the
    # three bits are identical. Every other stride gives independent
    # bits. Their increment law is a mixture of two subgroup averages.
    # An integer denominator lets us exhaust each three-label history.
    examples = list(partitions(range(8)))
    assert len(examples) == 4140
    checks = nonzero = 0
    for stride_count, steps in ((2, 1), (2, 2), (4, 3)):
        u = stride_count**steps
        increments = [u-1+4*int(i in (0, 7)) for i in range(8)]
        assert sum(increments) == 8*u
        # Check powering without assuming the mixture formula.
        law = [1]+[0]*7
        for _ in range(steps):
            raw = [stride_count-1+4*int(i in (0, 7)) for i in range(8)]
            law = [sum(law[j]*raw[i ^ j] for j in range(8)) for i in range(8)]
        assert law == [v*8**(steps-1) for v in increments]
        weights = [(i, j, k, increments[i ^ j]*increments[j ^ k]-u*u)
                   for i, j, k in product(range(8), repeat=3)]
        den = 8**3 * u*u
        for labels in examples:
            R = max(labels)+1
            diff = [0]*(R**3)
            for i, j, k, v in weights:
                diff[(labels[i]*R+labels[j])*R+labels[k]] += v
            assert sum(diff) == 0
            numer = sum(abs(v) for v in diff)
            # 2 TV <= (k-1) sqrt(R-1) / u, at k=3.
            assert (numer*u)**2 <= 4*(R-1)*den**2
            checks += 1
            nonzero += bool(numer)
    return checks, nonzero


def selection():
    # The explicit one-threshold margins use k=576, cutoff=336.
    k = 576
    for a, b in ((0, 1), (1, 3), (1, 2), (2, 3), (1, 1)):
        top = sum(comb(k, i)*a**i*(b-a)**(k-i) for i in range(336, k+1))
        if 3*a >= 2*b:
            assert 16*top >= 15*b**k
        else:
            assert 16*top <= b**k
    checks = 0
    for i in range(17):
        for t in range(5):
            for w in range(17-t):
                # Scale probabilities by 16.
                if w <= i <= w+t:
                    if i <= 1:
                        assert 15-w-t >= 10 and w <= 1
                    if i >= 15:
                        assert w-1 >= 10 and 15-w-t <= 0
                    checks += 1
    return checks


def budgets():
    tests = 0
    for d in range(11):
        # Conservative sufficient sample size for the one-sided VC tail.
        k = 576
        while (1 << (k//1152)) < 64*(2*k+1)**d:
            k *= 2
        p = 2**d
        D = 2**(d+1)-1
        assert 2*p > D
        B = 1 << (4*(1+(k-1)*p)-1).bit_length()
        for j in range(1, 121):
            n = 1 << j
            if 2*n < B*B:
                continue
            l = 2*n//B
            H = l//B
            assert H >= 1 and H & (H-1) == 0
            assert 2*n+(k-1)*p*(2*l+H.bit_length()-1) <= 4*n
            assert (B-1)*(H-1)+l <= 2*l
            for t in {0, n//2, n-1}:
                m = 8*n+t
                assert 16*(1 << m.bit_length()) == 256*n
                assert 16*(m+1) <= 256*n
                assert 3*m < 27*n
                tests += 1
    return tests


if __name__ == "__main__":
    print("families and dual equalities", *shatter())
    print("three-label laws and nonzero distances", *history())
    print("interval comparisons and clock boundaries", selection(), budgets())
