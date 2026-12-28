"""Integer checks of visible positions, parity identities and vote counts."""
from itertools import product
from math import comb
from random import Random


def power2ceil(n):
    return 1 << (n-1).bit_length()


def dimensions(J):
    w = 1
    while (2 * (2*w) * (2+2*w.bit_length())) <= J:
        w *= 2
    return w, 4*w*w, (4*w*w)**w


def insert_zero(v, d, b):
    a = b**d
    return v % a + v//a*a*b


def visible(i, w, b):
    return any(i//(b**d) % b == 0 for d in range(w))


def translate(offsets, b):
    # Choose one digit of a for each term, including repeated terms.
    a, step = 0, 1
    for x in offsets:
        a += ((-((a+x)//step)) % b)*step
        assert (a+x)//step % b == 0
        step *= b
    assert 0 <= a < step
    return a


def selector():
    prefix = 0
    for b, w, periods in [(4, 2, 3), (8, 3, 2), (16, 2, 4)]:
        n = b**w*periods
        seen = {insert_zero(v, d, b) for v in range(n//b) for d in range(w)}
        assert seen == {i for i in range(n) if visible(i, w, b)}
        prefix += w*(n//b)
    translations = 0
    for b, count in [(2, 3), (3, 2), (4, 2)]:
        for offsets in product(range(b**count), repeat=count):
            a = translate(offsets, b)
            assert all(visible(a+i, count, b) for i in offsets)
            translations += 1
    return prefix, translations


def mask(strides, M):
    values = [0]
    for h in strides:
        values = [v+M for v in values]+[v+h for v in values]
    return values


def parity_terms(strides, M, a):
    # Track every underlying independent source bit symbolically.
    terms = mask(strides, M)
    p = len(strides)
    assert sum(x+a >= p*M for x in terms) == 1
    assert max(terms)+a == p*M+a
    for h in strides:
        parity = set()
        for x in terms:
            j, i = divmod(x+a, M)
            src = i+j*h
            assert src < 2*M
            parity.symmetric_difference_update([src])
        assert not parity


def parity_checks():
    count = 0
    for p in range(1, 6):
        for strides in product(range(4), repeat=p):
            for a in range(8):
                parity_terms(strides, 64, a)
                count += 1
    return count


def schedule():
    rng = Random(271228)
    count = 0
    for J in (64, 96, 128, 200, 256, 384, 512, 1024, 2048, 4096):
        n = 1 << J
        w, b, period = dimensions(J)
        z = power2ceil(J)
        G = z**6
        assert period**2 <= n < ((4*(2*w)**2)**(2*w))**2
        assert 2*w*w*(n//b) == n//2
        assert G*4*(z.bit_length()-1) <= n-w.bit_length()
        assert all(not visible(n-i, w, b) for i in range(1, 1+w.bit_length()))
        for k in (2, 3, 5, 19, 576, 10000):
            for p in range(1, w.bit_length()):
                B = power2ceil(4*(1+(k-1)*p))
                M = 2*n//B
                H = M//B
                assert H >= 1
                assert 2*n+(k-1)*p*(2*M+H.bit_length()-1) <= 4*n
                assert M % (2*period) == 0
                for strides in ([0]*p, [H-1]*p, [rng.randrange(H) for _ in range(p)]):
                    terms = mask(strides, M)
                    a = translate(terms, b)
                    assert a < period
                    L = M//(2*period)
                    for x in (a, a+(L-1)*period):
                        assert x < M//2 and x+max(terms) < n
                        assert all(visible(x+i, w, b) for i in terms)
                        parity_terms(strides, M, x)
                    count += 1
    return count

def votes():
    count = 0
    for k in range(1, 8):
        for base in range(1 << k):
            # Distinct active gates, an unused gate, and at least one
            # positive visible bit in every row give these columns.
            cols = [base]+[base ^ (1 << i) for i in range(k)]
            for t in range(1 << k):
                other = [base ^ (1 << i) for i in range(k) if t >> i & 1]
                best = max(x.bit_count() for x in cols+other)
                assert best == min(k, base.bit_count()+1)
                assert len(set(cols+other)) == k+1
                count += 1
    return count


def exceptions():
    for J in range(4, 11):
        n = 1 << J
        for r in (n+2, n+3):
            if r == n+2:
                assert int(("01"*n)[:r], 2) == (1 << r)//3
            else:
                assert 1+int(("10"*n)[:r], 2) == ((2 << r)+2)//3
    for k in (576, 577, 1024):
        t = (7*k+11)//12
        for num, den in ((1, 3), (2, 3)):
            c = sum(comb(k, i)*num**i*(den-num)**(k-i) for i in range(t, k+1))
            assert 16*c <= den**k if num == 1 else 16*c >= 15*den**k


if __name__ == "__main__":
    print("insertion slots and translations", *selector())
    print("stride cancellations and scaled schedules", parity_checks(), schedule())
    print("maximum vote controls", votes())
    exceptions()
    print("14 endpoints and 6 binomial tails")
