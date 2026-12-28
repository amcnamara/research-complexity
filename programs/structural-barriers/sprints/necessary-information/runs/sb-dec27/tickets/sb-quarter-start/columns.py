"""Check event order, exact inverse images and the bounded-length residue test."""
from collections import Counter
from itertools import combinations, product
from math import ceil, isqrt, log2
from random import Random


def test_residues():
    a = 64
    count = ceil(16*a/log2(a))
    primes = [p for p in range(a, a*a+1)
              if all(p % j for j in range(2, isqrt(p)+1))][:count]
    assert len(primes) == count
    # A comparison of 64-bit positions, with slack for a factor of 64.
    w, n = 1, 0
    while w * primes[n] < 2**70:
        w *= primes[n]
        n += 1
    assert n*4 <= len(primes)
    assert sum(w % p == 0 for p in primes) == n
    for p in primes[n:]:
        w *= p
    assert all(w % p == 0 for p in primes)
    assert w >= 2**70
    print("residue count, largest collision set, unbounded multiple bits",
          len(primes), n, w.bit_length())


def inverse(seed, stats):
    m, c, L = 162, 3, 23
    N = 5*m+4*c
    # 3 local groups. In one group both later slots are terminal and in
    # another group just one is terminal. All column residues differ.
    groups = (7*L, 15*L+4, 25*L+8)
    cols = [(groups[0], groups[0]+2), (groups[0]+1, groups[0]+3),
            (groups[1], N-3), (groups[1]+1, N-2),
            (groups[2], N-1), (groups[2]+1, groups[2]+2)]
    used = {x for pair in cols for x in pair}
    residues = {x % L for x in used}
    assert len(residues) == len(used)
    rng = Random(seed)
    rest = list(set(range(N))-used)
    rng.shuffle(rest)
    rows = [tuple(sorted(rest[2*i:2*i+2])) for i in range(2*m)]
    bits = [[rng.randrange(2) for _ in range(c)] for _ in range(m)]
    def correct(j, u):
        return bits[j//2][u//2] == ((j ^ u) & 1)
    accepted = sorted(tuple(sorted(pair+cols[u])) for j, pair in enumerate(rows)
                      for u in range(2*c) if correct(j, u))
    for j, (p, r) in enumerate(rows):
        if (r % L in residues or r >= N-3 or
                any(B <= x < B+4 for B in groups for x in (p, r))):
            continue
        for u, adjust in product(range(2*c), range(2)):
            c1, c2 = cols[u ^ adjust]
            group = (c1,) if c2 >= N-3 else (c1, c2)
            terminal = (c2,) if c2 >= N-3 else ()
            assert (cols[u][0] < p) == (c1 < p)
            assert (cols[u][0] < r) == (c1 < r)
            if c1 < p:
                fixed, events, phase = group, [(p,), (r,)], "early"
            elif c1 < r:
                fixed, events, phase = (), [(p,), group, (r,)], "middle"
            else:
                fixed, events, phase = (), [(p,), (r,), group], "last"
            stats[phase] += 1
            want = correct(j, u ^ adjust)
            valid = {(0,)*(len(events)+1)} if want else set()
            candidates = []
            # Invert all full positives that have the required shape.
            # Even allow infeasible real gaps. This tests a superset.
            for word in accepted:
                if word[:len(fixed)] != fixed or (terminal and word[-1:] != terminal):
                    continue
                pos, shifts = len(fixed), [0]
                for event in events:
                    d = word[pos]-event[0]
                    if any(word[pos+k] != x+d for k, x in enumerate(event)):
                        break
                    shifts.append(d)
                    pos += len(event)
                else:
                    shifts.append(0)
                    diffs = [y-x for x, y in zip(shifts, shifts[1:])]
                    if all(d % L == 0 for d in diffs[1:]):
                        candidates.append((diffs[0], tuple(d//L for d in diffs[1:])))
            sets = []
            for i in range(1, 5):
                rate = i*L if fixed else i
                allowed = {(d//rate, *tail) for d, tail in candidates
                           if d % rate == 0}
                assert valid <= allowed
                sets.append(allowed)
                stats["extra inverse images"] += len(allowed-valid)
            for x, y in combinations(sets, 2):
                assert x & y == valid
                stats["pairs"] += 1
            # Quotient cancellation on either side of the true late hit.
            h = rng.randrange(-30, 100)
            t = r//L+h
            for x, y in ((p, 19), (c1, 187), (N, 550)):
                assert L*(t-y)-(r-x) == L*(h-y)+x-r%L
                stats["offsets"] += 1


if __name__ == "__main__":
    test_residues()
    stats = Counter()
    for s in range(4):
        inverse(s, stats)
    print(dict(stats))
    assert all(stats[x] for x in ("early", "middle", "last"))
