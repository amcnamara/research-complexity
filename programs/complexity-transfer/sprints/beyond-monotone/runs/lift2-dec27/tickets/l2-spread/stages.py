"""Exact finite tests for pooled scores on disjoint groups and for port masks."""
from collections import Counter
from itertools import product


def words(d):
    # OR of the two pair conjunctions. The fifth bit is irrelevant.
    yes = (3, 12)
    no = (5, 10 if d == 1 else 26)
    assert all((x & 3 == 3 or x & 12 == 12) == (x in yes) for x in yes + no)
    return yes, no


def groups():
    examples = contexts = tests = tight = 0
    for G, R, d in product((2, 3), (2, 3), (1, 2)):
        K = R - 1
        x, y = words(d)
        patterns = list(product((0, 1), repeat=R))
        mass = len(patterns)
        low = R*(1+d) + K
        pads = [(R+2*K)*d+4+j for j in range(G)]
        upper = [2*R+L for L in pads]
        inside = [range(low+K*d, hi-K*d+1) for hi in upper]
        W = sum(map(len, inside))

        def setting(j, i, w, coin):
            sample = [(y if t < i else x)[coin[t]] for t in range(R)]
            l = w-i-sum(a.bit_count() for a in sample)
            assert 0 <= l <= pads[j]
            return i, sum(a & 1 for a in sample), l

        for mode in range(5):
            def p(config):
                flags, ones, fill = zip(*config)
                other = (0, sum(ones), sum(fill), min(fill)*2 + max(ones),
                         sum(int(c + f >= 5) for c, f in zip(ones, fill)) +
                         int(sum(ones) >= 3 and sum(fill) >= 5))
                return sum(flags) + other[mode]

            M = 1+p([(K, R, L) for L in pads])
            hist = [0]*R
            last = None
            first = total = 0
            for j in range(G):
                start = end = 0
                for ext in product(patterns, repeat=G-1):
                    init = [setting(k, K, upper[k], ext[k]) for k in range(j)]
                    tail = [setting(k, 0, low, ext[k-1]) for k in range(j+1, G)]
                    table = {(i, w): [p(init+[setting(j, i, w, a)]+tail) for a in patterns]
                             for i in range(R) for w in range(low, upper[j]+1)}
                    for i, w in product(range(K), range(low, upper[j]+1-d)):
                        # A pathwise strengthening of the required tail inequality.
                        assert all(a+1 <= b < M for a, b in
                                   zip(table[i, w], table[i+1, w+d]))
                    left = sum(table[0, low])
                    right = sum(table[K, upper[j]])
                    width = right-left-K*mass
                    assert width >= 0
                    start += left
                    end += right
                    for i in range(1, R):
                        drift = sum(sum(table[i, w+d])-sum(table[i, w]) for w in inside[j])
                        assert 0 <= drift <= d*width
                    local = [0]*R
                    for w in inside[j]:
                        freq = Counter(t for i in range(R) for t in table[i, w])
                        for b in range(1, R):
                            hits = sum(h for _, h in freq.most_common(b))
                            local[b] += hits
                            hist[b] += hits
                    for b in range(1, R):
                        assert local[b] <= b*len(inside[j])*mass + K*d*width
                    contexts += 1
                if last is None:
                    first = start
                else:
                    assert start == last
                total += end-start
                last = end
            denom = mass**G
            assert total == last-first <= (M-1)*denom
            for b in range(1, R):
                bound = b*W*denom + K*d*(total-G*K*denom)
                assert hist[b] <= bound
                tight += int(hist[b] == bound)
                tests += 1
            examples += 1
    print("group examples", examples, "exteriors", contexts,
          "optimal list bounds", tests, "tight at actual endpoints", tight)


def masks():
    trials = tests = tight = 0
    R, L = 3, 6
    K = R-1
    # Complement the first mask in the last block. Vary the fifth
    # position independently in the middle block.
    for d in (1, 2):
        x, y = words(d)
        scores = range(R*(1+d)+K, R*2+L+1)
        for a, c in product(range(16), range(32)):
            m = (a, c, 15-a)
            short = 0
            for z in m[:K]:
                yes = sorted((t&z).bit_count() for t in x)
                no = sorted((t&z).bit_count() for t in y)
                short += sum(max(0, a0-b0) for a0, b0 in zip(yes, no))
            paths = []
            for i in range(R):
                for sample in product(*([y]*i + [x]*(R-i))):
                    needed = i+sum(t.bit_count() for t in sample)
                    active = sum((t&z).bit_count() for t, z in zip(sample, m))
                    paths.append((i, needed, active))
            for flags, pad in product(range(1<<K), range(1<<L)):
                hits = [0]*R
                increments = [(flags & ((1<<i)-1)).bit_count() for i in range(R)]
                prefix = [(pad & ((1<<l)-1)).bit_count() for l in range(L+1)]
                for w in scores:
                    freq = Counter(val+increments[i]+prefix[w-j] for i, j, val in paths)
                    for b in range(1, R):
                        hits[b] += sum(h for _, h in freq.most_common(b))
                for b in range(1, R):
                    bound = ((2*(b+K-flags.bit_count())+short)*len(scores) +
                             2*K*d*pad.bit_count()) * (1<<(R-1))
                    assert hits[b] <= bound
                    tests += 1
                    tight += int(hits[b] == bound)
                trials += 1
    print("mask examples", trials, "optimal list bounds", tests, "tight", tight)


if __name__ == "__main__":
    groups()
    masks()
