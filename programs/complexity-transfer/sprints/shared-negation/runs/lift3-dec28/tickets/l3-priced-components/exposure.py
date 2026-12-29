"""Exact checks on random prefixes and opposite rails with positive bypasses."""

from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def waiting():
    cases = 0
    for s in range(1, 12):
        for a in range(1, s+1):
            samples = list(combinations(range(1, s+1), a))
            for e in range(a+1):
                observed = sum(t[e] if e < a else s+1 for t in samples)
                assert observed*(a+1) == (e+1)*(s+1)*len(samples)
                cases += 1
    return cases


def records(n, u, mode):
    table = {}
    den = 4*5
    for z in range(1 << n):
        x = [(z >> i) & 1 for i in range(n)]
        a, b = x[0], x[1] & x[2]
        k = a+b
        first = [(1, 2, 1), (0, 3, 1), (2, 0, 2), (3, 1, 0)][mode]
        second = [(1, 3, 1), (4, 0, 1), (1, 1, 3), (0, 1, 4)][2*a+b]
        c, d = (x[2], x[3]) if b else (x[-1], x[2] | x[3])
        m = c+d
        left = 5*sum(first[:k])+first[k]*sum(second[:m])
        length = first[k]*second[m]
        seed = 8*a+4*b+2*c+d
        chosen = {(seed+i) % n for i in range(u)}
        # Opposite predictions are increasing in raw bits at each record.
        wrong = sum(int((x[(i+seed) % n] and not b) or (a and c)) == x[i]
                    for i in chosen)
        table[z] = (seed, left, length, wrong)
    return table, den


def check(n, u, mode):
    data, den = records(n, u, mode)
    weights = [0]*(1+u//4)
    count = 0
    for order in permutations(range(n)):
        seen = set()
        prior = None
        running = 0
        mask = 0
        for pos in range(n+1):
            rec, left, length, wrong = data[mask]
            if rec != prior:
                assert rec not in seen
                assert left >= running
                seen.add(rec)
                prior = rec
                running = left+length
            for e in range(wrong, len(weights)):
                weights[e] += length
            if pos < n:
                mask |= 1 << order[pos]
            count += 1
        assert running <= den
    assert count == (n+1)*factorial(n)
    for e, value in enumerate(weights):
        assert Fraction(value, count*den) <= Fraction(4 if e == 0 else 8*(e+1), u)
    return count


if __name__ == "__main__":
    total = sum(check(n, u, m)
                for n in range(4, 8) for u in range(1, n+1) for m in range(4))
    print(waiting(), "waiting time identities,", total, "weighted visits")
