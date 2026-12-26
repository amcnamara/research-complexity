"""Compare the small-bin certificate checks to actual simple graphs.

For these small orders the allowed tight multisets are obtained by direct
enumeration. The second pass simulates the counters with bit sets, one input
bit per possible internal graph, checking all labelled degree-bin assignments.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, groupby, product

from reach import graphs


@lru_cache(None)
def graphic(n):
    return {tuple(sorted(d)) for d in graphs(n)}


def floors(w, mask):
    out = [0]
    for i in range(1, w):
        out.append(i if mask >> (i-1) & 1 else out[-1])
    return out


@lru_cache(None)
def plans(tight, size):
    """Enumerate the possible hardwired load counts for given tight floors."""
    result = []
    groups = [(l, len(list(c))) for l, c in groupby(tight)]
    choices = []
    for l, count in groups:
        options = []
        for base in range(min(l, size)+1):
            for higher in range(count if base < min(l, size) else 1):
                options.append((base,)*(count-higher) + (base+1,)*higher)
        choices.append(options)
    for pattern in product(*choices):
        loads = sum(pattern, ())
        remainder = tuple(sorted(x-y for x, y in zip(tight, loads, strict=True)))
        if remainder not in graphic(len(tight)):
            continue
        c = sorted(loads, reverse=True)
        breaks = tuple((k, sum(c[:k])) for k in range(1, len(c)+1)
                       if k == len(c) or c[k] != c[k-1])
        result.append((sum(c), breaks))
    return result


def possible(d, floor):
    tight = tuple(x for x in d if x == floor[x])
    slack = tuple(x for x in d if x != floor[x])
    return any(total == sum(slack) and
               all(sum(min(k, z) for z in slack) >= s for k, s in breaks)
               for total, breaks in plans(tight, len(slack)))


def check(w):
    edges = list(combinations(range(w), 2))
    vectors = graphs(w)
    candidates = list(combinations_with_replacement(range(w), w))
    accepted = 0
    for mask in range(1 << (w-1)):
        floor = floors(w, mask)
        brute = set()
        for graph, d in enumerate(vectors):
            if all(not (graph >> j & 1) or min(d[x]-floor[d[x]], d[y]-floor[d[y]]) == 0
                   for j, (x, y) in enumerate(edges)):
                brute.add(tuple(sorted(d)))
        computed = {d for d in candidates if possible(d, floor)}
        assert computed == brute
        accepted += len(brute)
    print("slack", w, "tested", len(candidates)*2**(w-1), "feasible", accepted)


def simulate(w):
    """Hold the two rows fixed. Vary all bins on labelled internal vertices."""
    degree = graphs(w)
    all_bits = (1 << len(degree))-1
    comparisons = 0
    for mask in range(1 << (w-1)):
        floor = floors(w, mask)
        values = sorted(set(floor))
        bins = {l: [x for x in range(w) if floor[x] == l] for l in values}
        actual = defaultdict(int)
        need = defaultdict(int)
        for index, d in enumerate(degree):
            actual[tuple(floor[x] for x in d)] |= 1 << index
            M = sum(d)//2
            for i, x in enumerate(d):
                for m in range(M+1):
                    for a in range(max(0, x-(M-m)), min(m, x)+1):
                        need[i, m, a] |= 1 << index
        certified = defaultdict(int)
        # The labelled floors prescribe the bin choices. Enumerate which
        # labels are tight, then propagate only the remaining slack counters.
        for h in product(values, repeat=w):
            for flags in range(1 << w):
                tight = tuple(sorted(h[i] for i in range(w) if flags >> i & 1))
                for total, breaks in plans(tight, w-len(tight)):
                    m = (sum(tight)+total)//2
                    states = {(0,)*(1+len(breaks)): all_bits}
                    for i, l in enumerate(h):
                        exact = flags >> i & 1
                        nxt = defaultdict(int)
                        for d in ([l] if exact else bins[l][1:]):
                            for counters, active in states.items():
                                yes = active & need[i, m, d]
                                if not yes:
                                    continue
                                change = (0,)*len(counters) if exact else (
                                    d, *(min(k, d) for k, _ in breaks))
                                key = tuple(x+y for x, y in zip(counters, change, strict=True))
                                nxt[key] |= yes
                        states = nxt
                    for counters, passed in states.items():
                        if counters[0] == total and all(c >= target for c, (_, target)
                                                       in zip(counters[1:], breaks, strict=True)):
                            certified[h] |= passed

        # Compare to the quotient by observed bins of the actual edge order.
        # Every present profile must certify itself. Each certified profile
        # must reach the observed one through literal additions and bin ties.
        index = {h: j for j, h in enumerate(sorted(actual, key=sum))}
        at = [index[tuple(floor[x] for x in d)] for d in degree]
        prev = [set() for _ in index]
        for graph, high in enumerate(at):
            for j in range(graph.bit_length()):
                if graph >> j & 1:
                    low = at[graph ^ (1 << j)]
                    if low != high:
                        assert low < high
                        prev[high].add(low)
        below = []
        for j, pred in enumerate(prev):
            union = 1 << j
            for i in pred:
                union |= below[i]
            below.append(union)
        for h in certified.keys() | actual.keys():
            assert actual[h] & ~certified[h] == 0
            if not certified[h]:
                continue
            assert h in index
            for graph, target in enumerate(at):
                if certified[h] >> graph & 1:
                    assert below[target] >> index[h] & 1
                    comparisons += 1
    print("counters", w, "certified", comparisons)


if __name__ == "__main__":
    for w in range(2, 7):
        check(w)
    for w in range(2, 6):
        simulate(w)
