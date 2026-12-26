"""Controls for the area bound on planted rectangles. No circuit search."""
from itertools import combinations, permutations, product
from math import comb, factorial


def board_checks():
    plants = incidences = misses = 0
    for h in range(1, 5):
        r = 2*h - 1
        subsets = tuple(combinations(range(r), h))
        for rows, cols in product(subsets, repeat=2):
            plants += 1
            rect = set(product(rows, cols))
            for i, j in rect:
                perm = {(i, j)}
                perm.update(zip(sorted(set(rows)-{i}), sorted(set(range(r))-set(cols))))
                perm.update(zip(sorted(set(range(r))-set(rows)), sorted(set(cols)-{j})))
                assert len({x for x, y in perm}) == len({y for x, y in perm}) == r
                assert perm & rect == {(i, j)}
                assert rect - {(i, j)} <= set(product(range(r), repeat=2)) - perm
                incidences += 1
        for perm in permutations(range(r)):
            # The exceptional full rectangle passes no complement.
            for rows in subsets:
                assert len(set(range(r)) - {perm[i] for i in rows}) < h
                misses += 1
    return plants, incidences, misses


def rectangles():
    cases = 0
    for h in range(2, 61):
        r = 2*h - 1
        for a in range(1, h):
            for b in range(1, a+1):
                # Whole box avoidance, a >= b, with common denominator.
                q = comb(r-b, a)*comb(r, b)
                p = comb(h, a)*comb(h, b)
                assert q*2**a >= p*3**a
                assert 8*(q-p) >= a*b*p
                if h <= 4:
                    actual = sum(all(y >= b for y in perm[:a])
                                 for perm in permutations(range(r)))
                    assert actual*comb(r, a) == factorial(r)*comb(r-b, a)
                cases += 1
    # Keeping a term on h rows would break the claimed ratio at h=2.
    h, r, a, b = 2, 3, 2, 1
    assert comb(r-b, a)*comb(r, b)*2**a < comb(h, a)*comb(h, b)*3**a
    return cases


def thresholds():
    cases = 0
    for terms in range(1, 65):
        r = 1024*terms**2*2**terms+1
        h = (r+1)//2
        assert 2**(terms+1)*comb(r-h, terms) >= comb(r, terms)
        assert h*h >= 120*terms*2**terms
        assert 2**(terms+2)*(16*terms)**2 <= r
        for m in range(16*terms, 16*terms+65):
            assert 3**m >= terms*(1+m*m)*2**m
            cases += 1
    return cases


def exceptional():
    # Give one extra vertex to every plant. A distinct block of spokes at
    # that vertex tests the whole plant, leaving a clique one short on no.
    for h in range(2, 7):
        choices = comb(2*h-1, h)**2
        v = 2*choices
        k = (v+1)//2
        assert v-k+1 >= choices
        assert comb(k-1, 2) + k-1 == comb(k, 2)
        assert choices < 4*comb(v, 2)
    return 5


if __name__ == "__main__":
    print("plants, unique intersections, failed complete terms", board_checks())
    print("ordinary shapes", rectangles())
    print("large-term inequalities", thresholds())
    print("exceptional controls", exceptional())
