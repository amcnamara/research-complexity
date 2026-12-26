"""Check the two lifts and contrast their laws with independent samples."""
from itertools import combinations, permutations, product
from math import comb


def two_plants():
    # The fixed outside matching is identity. The two orientations are
    # enumerated independently for a common core plant.
    tested = asymmetric = 0
    for h in range(2, 7):
        l = max(1, h // 3)
        r = 2*h-1
        m = 2*l-1
        inside = range(m)
        outside = range(m, r)
        all_out = set(outside)
        available = set(product(range(r), repeat=2)) - set(product(inside, repeat=2))
        available -= {(i, i) for i in outside}
        choices = list(map(set, combinations(inside, l)))
        orientations = list(map(set, combinations(outside, h-l)))
        overlaps = set()
        for u, v in product(choices, repeat=2):
            present = available | set(product(u, v))
            extended = [(u | a, v | (all_out - a)) for a in orientations]
            for (a, b), (c, d) in product(extended, repeat=2):
                assert len(a) == len(b) == len(c) == len(d) == h
                assert len(a & c) == len(b & d)
                assert set(product(a, b)) | set(product(c, d)) <= present
                overlaps.add(len(a & c))
                tested += 1
        assert overlaps == set(range(l, h+1))
        # Uniform independent plants need not agree on the two overlaps.
        asymmetric += sum(comb(h, i)*comb(h-1, h-i)*comb(h, j)*comb(h-1, h-j)
                          for i, j in product(range(1, h+1), repeat=2) if i != j)
    assert asymmetric > 0
    return tested, asymmetric


def triple():
    tested = plants = 0
    residues = set()
    for h in range(2, 14):
        r = 2*h-1
        l, s = divmod(h+1, 3)
        m = 2*l-1
        residues.add(s)
        dummies = range(3*m, r)
        assert len(dummies) == 2*s
        for perm in permutations(range(m)):
            missing = {(3*i+a, 3*perm[i]+b)
                       for i, a, b in product(range(m), range(3), range(3))}
            missing |= {(i, i) for i in dummies}
            pi = [3*perm[i]+a for i in range(m) for a in range(3)] + list(dummies)
            tau = [3*i+(a+1) % 3 for i in range(m) for a in range(3)] + list(dummies)
            other = [pi[j] for j in tau]
            assert sorted(pi) == sorted(other) == list(range(r))
            assert set(enumerate(pi)) | set(enumerate(other)) <= missing
            assert all(tau[tau[tau[i]]] == i for i in range(r))
            assert sum(i == j for i, j in enumerate(tau)) == 2*s
            assert sum(i > j for k, j in enumerate(tau) for i in tau[:k]) % 2 == 0
            tested += 1
        choices = list(combinations(range(m), l))
        for u, v in product(choices, repeat=2):
            rows = {3*i+a for i in u for a in range(3)} | set(dummies[:s])
            cols = {3*j+a for j in v for a in range(3)} | set(dummies[s:])
            assert len(rows) == len(cols) == h+1
            assert all((i//3 in u and j//3 in v) if max(i, j) < 3*m
                       else i != j for i, j in product(rows, cols))
            plants += 1
    assert residues == {0, 1, 2}
    return tested, plants


if __name__ == "__main__":
    print("paired orientations and unequal-overlap controls:", two_plants())
    print("tripled permutations and plants:", triple())
