"""Exact finite controls for sb-noisy-growth. No dependencies outside Python."""

from fractions import Fraction as F
from itertools import combinations, product


def subsets(items):
    items = tuple(items)
    for k in range(len(items) + 1):
        for s in combinations(items, k):
            yield frozenset(s)


def old_signs():
    # One variable sign at two questions, with disjoint flip events.
    signs = ((-1, 1), (1, -1), (1, 1), (1, 1))
    for target in (-1, 1):
        for z in range(2):
            assert sum(target * r[z] != target for r in signs) == 1
            # Resending the sign obtained from the other question loses the bias.
            assert sum(target * r[1-z] * r[z] != target for r in signs) == 2
    assert sum(r[0] != r[1] for r in signs) == 2
    print("old signs: original error 1/4, cross-question error 1/2")


def eight_questions():
    # Seven nonconstant parity functions on the eight three-bit questions.
    # Six atoms have multiplicity 9 and the seventh multiplicity 10.
    zset = range(8)
    tapes = [r for r in range(1, 8) for _ in range(9 + int(r == 7))]
    assert len(tapes) == 64

    def sign(r, z):
        return (-1) ** ((r & z).bit_count())

    # Any possibly randomized bit gives zero *total* correlation for all +.
    for r in tapes:
        assert sum(sign(r, z) for z in zset) == 0

    worst = F(0)
    for i, j in combinations(zset, 2):
        agree = sum(sign(r, i) == sign(r, j) for r in tapes)
        assert agree in (27, 28)
        for target in (-1, 1):
            scores = [0] * 8
            for r, coin in product(tapes, (-1, 1)):
                bit = target * sign(r, i) if sign(r, i) == sign(r, j) else coin
                for z in zset:
                    scores[z] += target * sign(r, z) * bit
            assert scores[i] == scores[j] == 2 * agree
            assert sum(scores) == 0 and min(scores) < 0
            assert all(scores[k] * 20 >= 7 * 128 for k in (i, j))
            worst = max(worst, F(128 - scores[i], 256))
    assert worst == F(37, 128) < F(3, 10)
    print("eight questions: 28 pairs, worst error", worst, "joint correlation sum 0")


def adaptive_lists():
    # Every nonempty family of profiles on three questions. For each old
    # observer sign word, all possible actual profiles must be detectable.
    words = tuple(product(range(2), repeat=3))
    tried = 0
    for profiles in subsets(words):
        for g in words:
            tests = {
                next(z for z in range(3) if f[z] != g[z])
                for f in profiles if f != g
            }
            assert len(tests) <= len(profiles)
            for f in profiles:
                if all(g[z] == f[z] for z in tests):
                    assert g == f
                tried += 1
    # Fixed tests that merely distinguish the two profiles miss a wrong prediction.
    family = ((0, 0), (1, 0))
    actual, prediction = family[0], (0, 1)
    assert family[0][0] != family[1][0]
    assert actual[0] == prediction[0] and actual != prediction
    # 1/2 - (3-sqrt(2))*3/10 > 1/42, by squaring on the positive side.
    assert (F(2, 5) + F(1, 42)) ** 2 < 2 * F(3, 10)**2
    # The zero pattern fails on all 128 columns but removing any one fixes it.
    family = tuple(tuple(int(i == z) for z in range(128)) for i in range(128))
    assert len({w[:-1] for w in family}) == 128
    assert not any(family[-1][:-1]) and all(any(w) for w in family)
    for i in range(128):
        assert not any(family[i][:i] + family[i][i+1:])
    print("adaptive profiles:", tried, "separating-only negative control passed")


def overlaps():
    # Row 0 is the only true row. Vary Q, all predictions on active questions,
    # all votes off the legal domain, other survivors and the exception set.
    sides = (frozenset((0, 1, 2)), frozenset((0, 1, 3)), frozenset((0, 2, 3)))
    checked = hits = defaults = off = conflicts = 0
    for q in subsets(range(4)):
        domains = tuple(s & q for s in sides)
        if not domains[0]:
            continue
        labels = [
            tuple(dict(zip(sorted(d), bits)) for bits in product(range(2), repeat=len(d)))
            for d in domains
        ]
        for a in product(*labels):
            illegal = sorted(q - domains[0])
            for other in product(range(2), repeat=len(illegal)):
                vote = a[0] | dict(zip(illegal, other))
                for extra in subsets(i for i in (1, 2) if domains[i]):
                    rows = {0} | extra
                    failed = set()
                    for i, j in combinations(sorted(rows), 2):
                        diff = sorted(u for u in domains[i] & domains[j] if a[i][u] != a[j][u])
                        if not diff:
                            continue
                        u = diff[0]
                        conflicts += 1
                        off += int(u not in domains[0])
                        failed.update(k for k in (i, j) if a[k][u] != vote[u])
                    keep = rows - failed
                    assert 0 in keep
                    for i, j in combinations(keep, 2):
                        assert all(a[i][u] == a[j][u] for u in domains[i] & domains[j])
                    for t in subsets(rows):
                        listed = keep & t
                        for z in domains[0]:
                            checked += 1
                            # Reader membership tests use R only.
                            options = [i for i in listed if z in sides[i]]
                            if options:
                                hits += 1
                                assert all(a[i][z] == a[0][z] for i in options)
                            else:
                                defaults += 1
                                assert 0 in keep - t
    assert off and conflicts and defaults and hits
    print("overlap choices:", checked, "hits:", hits, "defaults:", defaults)
    print("comparisons:", conflicts, "outside true domain:", off)


def arithmetic():
    assert 2 * (F(1, 10**24) + F(4, 10**10)) < F(1, 10**9)
    assert F(1, 2) - 100 * F(1, 400) == F(1, 4)
    assert F(4, 10**10) - 100 * F(1, 10**12) > 0
    assert F(1, 3) - 4 * 10**10 * F(1, 10**14) > F(13, 40)
    assert F(13, 40) - F(1, 1000) > F(8, 25)
    assert F(613, 3000) * (F(5, 6) - F(1, 10**4)) - F(4, 3 * 10**4) > F(1, 6)
    # 3/10 < (3+sqrt(2))/14 < 13/40 and hence 1-2E > 7/20.
    assert (14 * F(3, 10) - 3)**2 < 2 < (14 * F(13, 40) - 3)**2
    assert F(7, 20) - F(1, 10) == F(1, 4)
    assert F(3, 20) - F(1, 10) == F(1, 20)
    assert 10**6 * F(1, 20)**2 / 2 == 1250
    assert F(2, 2**1250) < F(1, 10**5)
    rho = F(199, 200)
    assert rho + rho**(-100) / 1000 < 1
    assert rho**4000 < F(1, 10**6)
    assert F(1, 36 * 40) - F(1, 10**4) > F(1, 2000)
    print("return, clipping, loss and success constants passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    old_signs()
    eight_questions()
    adaptive_lists()
    overlaps()
    arithmetic()
