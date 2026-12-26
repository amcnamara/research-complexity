"""Integer checks for clipping, counting profiles and ordered digit choices."""

from itertools import product
from math import comb, log2, floor


def clips():
    trials = failures = 0
    # One word, two adjacent restricted-domain blocks. The input patterns
    # determine the largest legal domain at each of the four positions.
    patterns = [(1,) + v + (0,) for v in product(range(2), repeat=3)]
    for first, second, wire in product(patterns, patterns, range(2)):
        joined, domain = [], []
        for seg, a, b in ((first, 1, wire), (second, wire, 0)):
            domain.extend((not a or b or u <= v) for u, v in zip(seg, seg[1:]))
            cuts = [b or (a and c) for c in seg]
            assert cuts[0] == a and cuts[-1] == b
            if joined:
                assert joined.pop() == cuts[0]
            joined.extend(cuts)
        assert joined[0] == 1 and joined[-1] == 0
        assert all(not d or u <= v for d, u, v in zip(domain, joined, joined[1:]))
        naive = first[:-1] + (wire,) + second[1:]
        failures += any(d and u > v for d, u, v in zip(domain, naive, naive[1:]))
        trials += 1
    assert failures > 0
    print("joined patterns, failures without interior clipping", trials, failures)


def profiles():
    count = short = long = direct = 0
    for n in list(range(2, 49)) + [2**j+1 for j in (6, 9, 14, 19, 25)]:
        T = (n+1).bit_length()
        values = sorted(set(range(1, min(13, n+2))) | {n//2, n, n+1})
        for k, w, cap in product(values, repeat=3):
            den = k*w
            if cap == 1:
                continue
            if (cap-1)*den <= n+1:
                r = min(k, floor(T/log2(cap)))
                assert cap**(2*r) <= 2**(2*T)
                direct += 1
                continue
            # Estimate the logarithmic quotient then correct by exact powers.
            num = den+n+1
            r = min(k, floor(T/log2(num/den)))
            if r < 400:
                while num**r > (den**r << T):
                    r -= 1
                while r < k and num**(r+1) <= (den**(r+1) << T):
                    r += 1
            assert 1 <= r <= k
            h = k//r
            b = (n+h*w)//(h*w)
            assert (b-1)*den <= 2*r*(n+1)
            q = max(1, 4*(b-1))
            a = min(2*r, q+1) if r >= q else 2*r
            if r >= q:
                assert 2*(b-1)*((r+q-1)//q) <= r
                long += 1
            else:
                short += 1
            if den > n+1:
                assert b+a-1 <= 2+18*T
            c = comb(b+a-1, a)
            assert c <= 2**(5*T if den <= n+1 else 2+18*T)
            count += 1
    print("direct, interval, short, long", direct, count, short, long)


def positions():
    count = 0
    for d, w, k, z in product(range(2, 13), range(1, 12), range(1, 10), range(8)):
        for y in range(z+1):
            old = -w
            for i, parity in product(range(k), range(2)):
                prefix = i*z + (z if parity else y)
                base = prefix + (2*i+parity)*d*w
                assert base-old >= w
                old = base+(d-1)*w
            count += 1
    print("separated digit tables", count)


if __name__ == "__main__":
    clips()
    profiles()
    positions()
