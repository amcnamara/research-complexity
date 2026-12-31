"""Old payments, common cut exceptions, and changing the simplex dual."""
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from operator import and_

bits = 3
d, m, r = 8, 6, 4
n = d + m + r
scale = n**9
tau = Fraction(1, 9*(1 + scale))
threshold = 4
u = 2


def elementary(in_start, rare, tail):
    # Scores on old directions tau*(E_{u0,yj} + 2E_{z,yj}
    #                         - 2*rare*sum_i E_{tail_i,yj}).
    # Starts set z, ends clear it. Tail bits are unchanged on a switch.
    return tau * (1 - 2*in_start + 2*rare*tail.bit_count())


def cut_intersection():
    # Two slots, two shared rows per slot and one extra row.
    # Each recipient has all its prescribed edges. Other edges vary.
    quota, width, slots = 2, 5, 2
    cases = tied = 0
    for size in range(1, 5):
        all_src = (1 << size) - 1
        sets = range(all_src + 1)
        for boundary in range(1, size + 1):
            left = (1 << boundary) - 1
            parts = left, all_src ^ left
            for extra, cross, cap in product(sets, sets, range(1, size+2)):
                nbr = (left | cross, left, parts[1] | cross, parts[1], extra)
                values = [
                    quota * (size - x.bit_count()) +
                    sum(min(cap, (x & y).bit_count()) for y in nbr)
                    for x in sets
                ]
                optimum = min(values)
                minimizers = [x for x in sets if values[x] == optimum]
                tied += len(minimizers) > 1
                smallest = reduce(and_, minimizers)
                assert values[smallest] == optimum <= cap * width
                bad = 0
                for slot, src in enumerate(parts):
                    if any((x & nbr[j]).bit_count() < cap
                           for j in range(quota*slot, quota*(slot+1))
                           for x in minimizers):
                        bad += src.bit_count()
                assert quota * bad <= cap * width + quota * slots * (cap-1)
                cases += 1
    print("Slot cuts:", cases, "with ties:", tied)


def simplex():
    # Use a second start dual at the unchanged average of terminal words.
    z = 0
    words = [frozenset(X) for h in range(3) for X in combinations(range(d), h)]
    checked = 0
    for tail, j in product(range(1 << bits), range(m)):
        end = {5+i for i in range(bits) if tail & (1 << i)}
        start = end | {1, 2, z}
        coeff = sum(9**h for h in range(j+1))
        paid = {}
        for data in words:
            u = len(data & end)
            gap = len(data & start) - u
            paid[data] = Fraction(scale * coeff * gap * (gap + 1), 2*len(words))
            checked += 1
        assert paid[frozenset({z})] == Fraction(scale * coeff, len(words)) >= 1
        assert min(paid.values()) == 0
    print("Simplex payments at fixed preimages:", checked)


def main():
    blocks = list(range(1 << bits))
    active = {}
    checked = 0
    for tag in product(range(m), (False, True)):
        read, rare = tag
        scores = {}
        for tail in blocks:
            positive = []
            for j in range(m):
                mul = 9**(j-read) if j >= read else 0
                start = mul * elementary(1, rare, tail)
                end = mul * elementary(0, rare, tail)
                assert end >= 0  # the compatible zero endpoint
                loss = (1 + scale) * (0 - min(0, start))
                if any(positive):
                    assert loss >= 1
                if loss:
                    assert not rare or tail == 0
                positive.append(loss > 0)
                scores[j] = scores.get(j, 0) + min(1, loss)
                checked += 1
            if any(positive[:m-u]):
                active.setdefault(tag, set()).add(tail)
        if len(active.get(tag, set())) >= threshold:
            assert all(scores[j] >= threshold for j in range(m-u, m))
        if read == m-1:
            assert max(scores.values()) < threshold
    removed = set().union(*(v for v in active.values() if len(v) < threshold))
    assert removed == {0}
    assert len(removed) <= 2*m*threshold
    print("Old segment payments:", checked, "discarded block labels:", sorted(removed))
    cut_intersection()
    simplex()


if __name__ == "__main__":
    main()
