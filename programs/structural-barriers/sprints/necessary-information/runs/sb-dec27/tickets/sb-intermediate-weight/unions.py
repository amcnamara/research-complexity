"""Exhaustive union and interval tests on all 3 by 3 incidence arrays."""
from functools import lru_cache
from itertools import product


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


def union(stars, subset):
    u = 0
    for x in range(len(stars)):
        if subset >> x & 1:
            u |= stars[x]
    return u


def interval_test(stars):
    @lru_cache(None)
    def length(covered):
        return max((1 + length(covered | u) for u in stars if u & ~covered),
                   default=0)

    rank = length(0)
    candidates = list({union(stars, a) for a in range(8)})
    traces = []
    for xstar in stars:
        traces.append(sum(1 << i for i, h in enumerate(candidates)
                          if not xstar & ~h))
    avoid = []
    for b in range(8):
        avoid.append(sum(1 << i for i, h in enumerate(candidates)
                         if not b & h))
    for f in (traces, avoid):
        for s in subsets((1 << len(candidates))-1):
            if s.bit_count() == rank + 1:
                assert len({a & s for a in f}) < (1 << (rank+1))

    # Every nonempty left side gives the full common right side.
    # All assignments with a positive and a negative side are tested.
    pairs = tests = 0
    for b in range(8):
        unsafe = union([u if b & u else 0 for u in stars], 7)
        available = union(stars, 7) & ~unsafe
        for e in subsets(available):
            if not b or not e:
                continue
            pairs += 1
            certs = []
            for x, c in enumerate(stars):
                if not c & e:
                    continue
                cert = traces[x] & avoid[b]
                certs.append(cert)
                for mask in range(1, 8):
                    if not mask >> x & 1:
                        continue
                    common = 7
                    for v in range(3):
                        if mask >> v & 1:
                            common &= stars[v]
                    if common & e:
                        h = union(stars, mask)
                        assert cert >> candidates.index(h) & 1
            # Uniform independent activation. Clear every forbidden
            # position and check the product bound by integer arithmetic.
            safe = avoid[b]
            good = 0
            for draw in subsets(safe):
                if all(draw & cert for cert in certs):
                    assert not (e & ~union(candidates, draw))
                    assert not (b & union(candidates, draw))
                    good += 1
                tests += 1
            num, den = 1, 1
            for c in certs:
                den *= 1 << c.bit_count()
                num *= (1 << c.bit_count()) - 1
            assert good * den >= num * (1 << safe.bit_count())
    return pairs, tests


if __name__ == "__main__":
    counts = [interval_test(stars) for stars in product(range(8), repeat=3)]
    print("arrays, side pairs, allowed draws", len(counts), *map(sum, zip(*counts)))
