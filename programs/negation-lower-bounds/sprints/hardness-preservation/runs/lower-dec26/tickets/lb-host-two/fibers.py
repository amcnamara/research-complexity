"""Count intersections and ambiguous order bins on small finite measures."""
from itertools import product
from math import comb
from random import Random


def fibers():
    cases = transcripts = 0
    for m, s in ((4, 2), (5, 3)):
        words = [x for x in range(1 << m) if x.bit_count() == s]
        for mask in range(1, 1 << len(words)):
            part = [x for i, x in enumerate(words) if mask >> i & 1]
            for t in (1, 2):
                counts = [sum(x & z == z for x in part)
                          for z in range(1 << m) if z.bit_count() == t]
                # Unnormalized triples, allowing repetitions.
                assert sum(n**3 for n in counts) == sum(
                    comb((x & y & z).bit_count(), t) for x, y, z in product(part, repeat=3))
                cases += 1
                for n in counts:
                    if n * 2 <= len(part):
                        # If this transcript is accepting, every word
                        # missing a hidden pivot is a false positive.
                        assert len(part) <= 2 * (len(part) - n)
                        transcripts += 1
    return cases, transcripts


def pack(weights, cap):
    bins, cur, mass = [], [], 0
    for i, w in enumerate(weights):
        if cur and w + mass > cap:
            bins.append(cur)
            cur, mass = [], 0
        if w > cap:
            bins.append([i])
        else:
            cur.append(i)
            mass += w
    if cur:
        bins.append(cur)
    return bins


def orders():
    rng = Random(442)
    trials = boundaries = 0
    for _ in range(200):
        weights = [rng.randrange(7) for _ in range(9)]
        assert sum(weights)
        for cap in (1, 3, 8, 16):
            bins = pack(weights, cap)
            assert sum(bins, []) == list(range(len(weights)))
            assert len(bins) * cap <= 5 * sum(weights) + cap
            for allowed in product((0, 1), repeat=len(weights)):
                runs = sum(a and (i == 0 or not allowed[i-1]) for i, a in enumerate(allowed))
                ambiguous = [b for b in bins if any(allowed[i] != allowed[b[0]] for i in b)]
                assert len(ambiguous) <= 2 * runs
                assert sum(weights[i] for b in ambiguous for i in b) <= 2 * runs * cap
                trials += 1
                boundaries += bool(ambiguous)
    return trials, boundaries


if __name__ == "__main__":
    print("moments and transcript bounds", fibers())
    print("sections and ambiguous cases", orders())
