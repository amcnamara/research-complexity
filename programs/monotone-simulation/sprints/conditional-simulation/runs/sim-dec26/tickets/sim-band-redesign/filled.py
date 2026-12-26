"""Checks for spreading actual pivot probability and recounting on the array."""
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import product
from random import Random


def recount(keys):
    # First zero of each new run, recorded in the original ordered scores.
    seq = sorted(keys)
    return [y for x, y in zip(seq, seq[1:]) if (x & 1) and not (y & 1)]


def trial():
    rng = Random(196)
    windows = drops = removed = 0
    for _ in range(350):
        m = rng.randrange(2, 16)
        c = 2*m+1
        D = 2*c+rng.randrange(2, 30)
        width = D-2*c-1
        G = rng.randrange(D+1, 6*D)
        T = rng.randrange(G, 9*G)
        bins = Counter(G*t//T for t in range(T))
        assert min(bins.values()) == T//G and max(bins.values()) == (T+G-1)//G
        law = [(2*rng.randrange(1, m+1), 2*rng.randrange(m)+1)
               for _ in range(rng.randint(1, 12))]
        counts = Counter()
        for z, (y, n) in product(bins, law):
            counts[2*(D+z+y)+1] += bins[z]
            counts[2*(D+z+n)] += bins[z]
        assert sum(counts.values()) == 2*len(law)*T
        for r in range(D+c, D+G):
            assert min(counts[2*r], counts[2*r+1]) >= len(law)*(T//G)
        keep = {x for x in counts if rng.random() > .14}
        removed += len(counts)-len(keep)
        cuts = recount(keep)
        drops += len(cuts)
        bad = {k for k in range(G-c)
               if not {2*(D+k+c), 2*(D+k+c)+1} <= keep}
        assert sum(counts[x] for x in counts if x not in keep) >= len(bad)*len(law)*(T//G)
        missing = 0
        for z in range(D, G):
            s = set(range(z-D+c+1, z-c))
            assert len(s) == width
            miss = len(s & bad)
            missing += miss*bins[z]
            # Worst possible two relative addresses over the words.
            left, right = 2*(z+c), 2*(D+z)
            assert bisect_right(cuts, right)-bisect_right(cuts, left) >= width-1-miss
            windows += 1
        assert missing <= width*len(bad)*max(bins.values())
    return windows, drops, removed


def overlap():
    # Every intermediate threshold for each pair in each weight interval.
    trials = sharp = 0
    for m in range(2, 14):
        for l in range(m+1):
            for h in range(m-l+1):
                positions = defaultdict(set)
                for k in range(2*m+3):
                    for y in range(l, l+h+1):
                        for z in range(y, l+h+1):
                            lo = 2*(k+2*y)+1
                            hi = 2*(k+2*z+1)
                            for cut in range(lo+1, hi+1):
                                positions[cut].add(k)
                top = max(map(len, positions.values()))
                assert top <= 2*h+1
                sharp += top == 2*h+1
                trials += 1
    return trials, sharp


def envelopes():
    rng = Random(226)
    charges = 0
    for _ in range(360):
        m = rng.randrange(2, 18)
        l = rng.randrange(m)
        h = rng.randrange(m-l)
        c = 2*m+1
        D = 3*c+1
        G = 4*D
        weights = Counter()
        chosen = set()
        for k in range(G):
            if rng.random() < .2:
                continue
            # A mixture of frequencies on a set of admissible thresholds.
            y = rng.randrange(l, l+h+1)
            n = rng.randrange(y, l+h+1)
            options = [rng.randint(2*(D+k+2*y)+2, 2*(D+k+2*n+1)) for _ in range(5)]
            for t, v in Counter(options).items():
                weights[t] = max(weights[t], v)
            chosen.add(k)
        for z in range(D, G):
            mass = sum(v for t, v in weights.items() if 2*(z+c) < t <= 2*(D+z))
            assert (2*h+1)*mass >= 5*len(chosen.intersection(range(z-D+c+1, z-c)))
            charges += 1
    return charges


if __name__ == "__main__":
    print("windows, retained falls, omitted scores", trial())
    print("overlap bounds, sharp", overlap())
    print("maximum coefficient comparisons", envelopes())
