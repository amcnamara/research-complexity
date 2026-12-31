"""Exact checks for the common rank allowance on mixed observations."""

from collections import defaultdict
from itertools import combinations, product
from random import Random


def switched(p, root, e):
    a, b = e
    c, f = root
    x = list(p)
    x[a], x[c] = x[c], x[a]
    x[b], x[f] = x[f], x[b]
    return tuple(x)


def hamming(p, q):
    return sum(i != j for i, j in zip(p, q))


def check(placements, d, m):
    n = len(placements[0])
    roots = [(2*i, 2*i+1) for i in range(len(placements))]
    classes = defaultdict(lambda: defaultdict(dict))
    choices = []
    for i, p in enumerate(placements):
        assert p[2*i] == p[2*i+1] == -1
        groups = [[a for a, g in enumerate(p) if g == j] for j in range(m)]
        assert all(len(group) == d for group in groups)
        choices.append(groups)
        for g, h in combinations(range(m), 2):
            for a, b in product(groups[g], groups[h]):
                w = switched(p, roots[i], (a, b))
                e = tuple(sorted((a, b)))
                assert i not in classes[w][e]
                classes[w][e][i] = (g, h)

    # All coefficients below are integral. Group arguments never use unused positions.
    def t(i, j):
        return 0 if i == j else m*min(i, j)+max(i, j)+1

    seen = {}
    total = excess = residual = incidences = changed_pairs = 0
    for w, row in classes.items():
        source = defaultdict(set)
        for e, owners in row.items():
            for i in owners:
                for a in e:
                    source[a].add(placements[i][a])
                    assert w[a] == -1

        for e, owners in row.items():
            total += 1
            types = set(owners.values())
            excess += len(types)-1
            fixed = {a: next(iter(source[a])) for a in e if len(source[a]) == 1}
            for i, typ in owners.items():
                value = t(*typ)
                for word in product(*choices[i]):
                    incidences += 1
                    deleted = set(e).intersection(word)
                    missing = set(range(m)) - {w[x] for x in word}
                    assert missing == {placements[i][a] for a in deleted}
                    assert {x for x in word if w[x] == -1} == deleted
                    linear = 0
                    for a in deleted.intersection(fixed):
                        g = fixed[a]
                        linear += sum(t(g, h) for h in range(m))
                        linear -= sum(t(g, w[x]) for x in word if w[x] != -1)
                    base = (1-len(fixed))*t(*min(types))
                    adjust = 0
                    if len(deleted) == 2:
                        assert tuple(sorted(missing)) == typ
                        adjust = (1-len(fixed))*(t(*sorted(missing))-t(*min(types)))
                        assert linear + base + adjust == value
                    else:
                        assert not linear

            if fixed or len(types) == 1:
                continue
            residual += len(types)-1
            pairs = set()
            uncharged = set()
            for i, typ in owners.items():
                p = placements[i]
                direct = False
                for f, rivals in row.items():
                    for j in rivals:
                        q = placements[j]
                        changed = [a for a in set(e).intersection(f) if p[a] != q[a]]
                        if len(changed) != 2 and not (changed and f != e):
                            continue
                        direct = True
                        if f != e:
                            changed_pairs += 1
                        assert hamming(p, q) <= 8
                        outside = set(range(n)) - set(roots[i]) - set(roots[j])
                        diffs = {a for a in outside if p[a] != q[a]}
                        assert {a for a in diffs if p[a] != -1} == set(e)
                        assert seen.setdefault((i, j), (w, e)) == (w, e)
                        pairs.add((i, j))
                if not direct:
                    uncharged.add(tuple(p[a] for a in e))
            assert pairs and len(uncharged) <= 2
            assert len(types) <= len(pairs)+len(uncharged)
            assert len(types)-1 <= 2*len(pairs)
    assert residual <= 2*len(seen)
    return total, excess, residual, incidences, changed_pairs


def examples():
    rng = Random(147)
    # Three types in one class, with neither endpoint determined.
    base = (0, 1, 0, 2, 1, 2, -1, -1)
    p = [switched(base, (a, a+1), (6, 7)) for a in [0, 2, 4]]
    assert len({(q[6], q[7]) for q in p}) == 3
    yield p, 2, 3

    # Different deleted pairs sharing one endpoint at a common switched price.
    base = (0, 1, 0, 2, 1, 2, -1, -1, -1)
    yield [switched(base, (a, a+1), e)
           for a, e in zip([0, 2, 4], [(6, 7), (6, 7), (6, 8)])], 2, 3

    # Same deleted pair with reversed assignments. The type stays fixed.
    base = (0, 1, 0, 1, 2, 2, -1, -1)
    yield [switched(base, (0, 1), (6, 7)), switched(base, (2, 3), (7, 6))], 2, 3
    for d, m, extra in ((2, 4, 0), (2, 3, 1), (3, 3, 0), (3, 4, 1), (4, 3, 2)):
        active = [i for i in range(m) for _ in range(d)]
        for _ in range(7):
            rng.shuffle(active)
            base = tuple(active + [-1]*(extra+2))
            p = []
            for a in range(0, len(active)-1, 2):
                if base[a] == base[a+1]:
                    # Include less structured labelings as well.
                    tmp = list(active)
                    rng.shuffle(tmp)
                    x = tuple(tmp + [-1]*(extra+2))
                else:
                    x = base
                p.append(switched(x, (a, a+1), (len(base)-2, len(base)-1)))
            yield p, d, m


if __name__ == "__main__":
    results = [check(p, d, m) for p, d, m in examples()]
    assert results[0][2] >= 2 and results[1][-1] > 0
    print("Families, classes, excess, residual, words, different-pair witnesses",
          len(results), *map(sum, zip(*results)))
