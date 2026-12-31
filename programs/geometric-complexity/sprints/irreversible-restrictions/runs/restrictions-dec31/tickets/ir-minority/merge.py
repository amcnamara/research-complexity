"""Small exact tests of affine superposition, interaction charges and the guard example."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def subsets(indices):
    ids = tuple(indices)
    return [frozenset(s) for r in range(len(ids)+1) for s in combinations(ids, r)]


def hinge(z):
    return max(z, 0)


def coherent(g, moves):
    if g == 0:
        return min(moves) >= 0 or max(moves) <= 0
    if g < 0:
        return coherent(-g, [-x for x in moves])
    return sum(x != 0 for x in moves) <= 1 or sum(hinge(-x) for x in moves) <= g


def hinges():
    cases = 0
    sets = subsets(range(4))
    for g in range(-3, 4):
        for changes in product(range(-3, 4), repeat=4):
            exact = all(hinge(g+sum(changes[i] for i in s)) ==
                        hinge(g)+sum(hinge(g+changes[i])-hinge(g) for i in s)
                        for s in sets)
            assert coherent(g, changes) == exact
            cases += 1
    return cases


def dot(row, vals):
    return sum(x*y for x, y in zip(row, vals))


def signed_paths():
    rng = Random(17001)
    n = 8
    counts = [0, 0, 0]
    for _ in range(2000):
        rows = [[rng.randrange(-2, 3) for _ in range(i)] for i in range(n)]
        raw = [rng.randrange(-3, 4) for _ in rows]
        out = [rng.randrange(-2, 3) for _ in rows]

        def execute(slots):
            gaps, values = [], []
            for i, row in enumerate(rows):
                g = raw[i]+dot(row, values)
                gaps.append(g)
                values.append(slots[i]*g if i in slots else hinge(g))
            return gaps, values

        mask = {i: rng.randrange(2) for i in range(n) if rng.randrange(3)}
        alternatives = [execute({i: b for i, b in mask.items() if i % 3 == a})
                        for a in range(3)]
        base = execute({})
        blended = [[sum(z[k][i] for z in alternatives)-2*base[k][i]
                    for i in range(n)] for k in range(2)]
        g, x = blended
        errors, proof = [], True
        for i, row in enumerate(rows):
            assert g[i] == raw[i]+dot(row, x)
            adjusted = g[i]-dot(row, errors)
            if i in mask:
                errors.append(x[i]-mask[i]*adjusted)
            else:
                errors.append(0)
                proof &= x[i] == hinge(adjusted)
        _, real = execute(mask)
        # No scalar agreement is presumed in these arbitrary test graphs.
        assert proof == all(real[i] == x[i] for i in range(n) if i not in mask)
        if proof:
            assert dot(out, x)-dot(out, real) == dot(out, errors)
            counts[0] += 1
            if any(errors):
                counts[1] += 1
                if dot(out, errors) == 0:
                    counts[2] += 1
    assert min(counts) > 0
    return counts


def charge():
    # One shared helper covers two marked gates. The other edges drop
    # one proposal each. Seven underlying gates have overlapping owners.
    owners = [{0}, {0, 1}, {1, 3}, {1, 2}, {2}, {3}, {2, 3}]
    p = [F(1, 2), F(1, 3), F(3, 5), F(2, 3)]
    drop, repair = [{0, 1}, {1, 2, 3}], [{0, 2}, {1, 2}]
    w = [sum(i in o for o in owners) for i in range(4)]

    def product_of(seq):
        ans = F(1)
        for x in seq:
            ans *= x
        return ans

    def prob(e):
        return product_of(p[i] for i in e)

    bound = sum(1-product_of(1-p[i] for i in o) for o in owners)
    bound -= sum(min(w[i] for i in e)*prob(e) for e in drop)
    bound -= 2*min(1, sum(prob(e) for e in repair))
    avg, best = 0, 0
    for s in subsets(range(4)):
        kill = {min(e, key=lambda i: (w[i], i)) for e in drop if e <= s}
        kept = s-kill
        assert not any(e <= kept for e in drop)
        gain = sum(bool(o & kept) for o in owners) - 2*any(e <= s for e in repair)
        weight = prob(s)*product_of(1-p[i] for i in range(4) if i not in s)
        avg += weight*gain
        best = max(best, gain)
    assert best >= avg >= bound
    return bound, avg, best


def obstructions():
    vertices = range(4)
    sets = subsets(vertices)
    edges = [s for s in sets if len(s) >= 2]
    # Real controls. At most one selected term can be positive.
    for a, b, l, s in product(range(-4, 13), range(-2, 3), range(-4, 5), range(-1, 2)):
        cap = hinge(-l-abs(s))
        active = [min(cap, hinge(min(a-(2*j-1)*b, (2*j+1)*b-a))) for j in vertices]
        assert sum(active) <= cap
        for e in edges:
            scale = 2*len(e)-1
            base = l-len(e)*hinge(-b)
            amount = sum(active[j] for j in e)
            assert hinge(scale*base+2*amount) == scale*hinge(base)
    count = 0
    # L = -1, s = 0. Each subset forces the corresponding capped terms on.
    for family in subsets(edges):
        for chosen in sets:
            output_positive = any(hinge(1-2*len(e)+2*len(chosen & e)) for e in family)
            assert output_positive == any(e <= chosen for e in family)
            count += 1
    return count


if __name__ == "__main__":
    print("hinge tests", hinges())
    print("retained agreement, nonzero errors, net zero", signed_paths())
    print("guarantee, average, best", *charge())
    print("hypergraph cases", obstructions())
