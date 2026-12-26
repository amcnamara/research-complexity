"""Check the clipped bound on all subintervals and both choices of label."""
from itertools import product
from order import columns, E, O
from transfer import vote, label, weight


GRAPHS = list(product(range(8), range(8), range(2)))
INTERVALS = [(l, u) for l in range(4) for u in range(l, 4)]
PAIRS = {(l, u): [(y, n) for y, n in product(range(8), repeat=2)
                   if vote(y) and not vote(n)
                   and l <= y.bit_count() <= u and l <= n.bit_count() <= u]
         for l, u in INTERVALS}


def one(r, layers, counts):
    h = len(layers)
    cols = {w: columns([(r[g][w-weight(g)], label(g)) for g in GRAPHS])
            for w in layers}
    k = {w: 1+len(cols[w][0]) for w in layers}
    R, K = sum(k.values())-h, max(k.values())
    D = [max(r[g][-1]-r[g][0] for g in GRAPHS if label(g) == side)
         for side in (0, 1)]
    for (l, u), pairs in PAIRS.items():
        if not pairs:
            continue
        d = u-l
        overlap = max(sum(w <= a <= w+d for w in layers) for a in layers)
        for side in (0, 1):
            p = u if side else l
            loss, votes, refs = {}, {}, {}
            for g in GRAPHS:
                i, f = g[2], label(g)
                if not l <= g[i].bit_count() <= u:
                    continue
                charges, odd, even = [], [], []
                for w in layers:
                    t = w-weight(g)
                    pos = t+g[i].bit_count()-p
                    mid = t + ((1 if side else -1) if f == side else 0)
                    odd.append(O(cols[w], r[g][pos], f))
                    even.append(E(cols[w], r[g][mid]))
                    span = r[g][t+(1 if f else d)]-r[g][t-(d if f else 1)]
                    charges.append(min(k[w], span) if f == side else 0)
                    counts[2] += f == side and span > k[w]
                    if f:
                        assert odd[-1]+charges[-1] >= even[-1]+1
                    else:
                        assert odd[-1] <= even[-1]+charges[-1]
                loss[g], votes[g], refs[g] = map(sum, (charges, odd, even))
                steps = [v-u0 for u0, v in zip(r[g], r[g][1:])]
                assert loss[g] <= overlap*sum(min(K, a) for a in steps)
                assert sum(x > 0 for x in charges) <= overlap*sum(a > 0 for a in steps)
                counts[0] += 1
            bound = 2*h-R-2*max(loss.values())
            old = 2*h-R-(2*(d+1)-1)*min(D)
            counts[3] += old <= 0 < bound
            for (a, b), (x, y) in product(pairs, repeat=2):
                Y, N = [(a, x, 0), (b, x, 1)], [(b, x, 0), (b, y, 1)]
                assert refs[N[0]] <= refs[Y[1]]
                gap = sum(votes[g] for g in Y)-sum(votes[g] for g in N)
                exact = 2*h-R-sum(loss[g] for g in Y+N)
                assert gap >= exact >= bound
                counts[1] += 1
                counts[4] += gap == exact


def main():
    counts = [0]*5
    for mask in (0, 1, 7, 29, 127):
        for big in (1, 4):
            for start in range(2, 13, 2):
                rank = {}
                for g in GRAPHS:
                    offset = ((g[0]+8*g[1]+64*g[2]) & mask).bit_count()
                    rank[g] = [big*int(t+offset >= start)+int(t+offset >= start+5)
                               for t in range(25)]
                for layers in ((12,), (11, 12, 13), (10, 13, 16, 19), tuple(range(10, 20))):
                    one(rank, layers, counts)
    assert min(counts) > 0
    print("tracks, telescopes, clips, extra positive tests, tight", counts)


if __name__ == "__main__":
    main()
