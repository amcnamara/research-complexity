"""Two adverse checks. The genuine copy tags and an abstract independent family."""

from itertools import combinations, product
from replay import Moments, Rows, cells, check_rows


def priced_nonprefix():
    p = 8
    groups = cells(p)
    model = Moments(p)
    rows = Rows(model)
    central = list(groups[p-1])
    last = (3, 4)
    penultimate = (0, 7)
    order = [e for e in central if e not in (last, penultimate)] + [penultimate, last]
    ranks = {}
    prefixes = {()}
    prepared = {(): 0}
    for c, group in enumerate(groups):
        indices = order if c == p-1 else list(group)
        ranks.update((e, i+1) for i, e in enumerate(indices))
        for k in range(1, len(group)+1):
            prefixes.add(tuple(sorted(indices[:k])))
            for s in combinations(group, k):
                s = tuple(sorted(s))
                state = model.encode(s, c)
                for i in model.external.values():
                    state[i] ^= 1
                prepared[s] = check_rows(rows, state, s)
    assert len(prefixes) == p*p + 1
    assert len(prepared) == 1 + sum(2**len(g)-1 for g in groups)

    def scaled(s):
        k = len(s)
        return 4 * (k*(k+1)//2 - sum(ranks[i] for i in s)) + prepared[s]

    wanted = tuple(sorted(e for e in central if e != penultimate))
    standard = tuple(sorted(order[:-1]))
    assert (prepared[wanted], prepared[standard]) == (904, 884)
    assert standard in prefixes and wanted not in prefixes
    highest = max(map(scaled, prepared))
    best_prefix = max(map(scaled, prefixes))
    assert (highest, best_prefix) == (900, 884)
    assert {s for s in prepared if scaled(s) == highest} == {wanted}
    print(f"p=8, prepared={len(prepared)}, prefixes={len(prefixes)}, "
          f"best={highest}/4, prefix={best_prefix}/4")


def read_bits():
    # One diagonal of length three. Test every binary table and its probes.
    p = 3
    m = 1100*p
    scale = 16*m
    sets = [frozenset(s) for k in range(p+1) for s in combinations(range(p), k)]
    checked = 0
    for flags in product((0, 1), repeat=len(sets)-1):
        table = dict(zip(sets, (0, *flags), strict=True))
        for target in sets[1:]:
            order = sorted(range(p), key=lambda e: e not in target)
            z = {e: scale*(j+1) + (-2*m if e in target else 2*m)
                 for j, e in enumerate(order)}
            values = {}
            for s in sets:
                k = len(s)
                tag = 4*k + table[s]
                base = scale*k*(k+1)//2 - sum(z[e] for e in s)
                values[s] = base + max(tag, 4*k-8*(tag-4*k), m-8*(m-tag))
            highest = max(values.values())
            assert {s for s in sets if values[s] == highest} == {target}
            assert highest - (2*m+4)*len(target) == table[target]
            checked += 1
    print(f"one-list probes={checked}")


if __name__ == "__main__":
    assert __debug__
    priced_nonprefix()
    read_bits()
