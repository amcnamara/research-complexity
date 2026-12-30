"""Finite checks for common-box-rank. Python 3, no external dependencies."""

from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dense-orders"))
from checks import Moments, Rows, cells, check_rows  # noqa: E402


def near_switch(p):
    # Use the parent's actual copy counts and physical products for each prepared subset.
    model = Moments(p)
    rows = Rows(model)
    m = 1100 * p
    assert rows.m <= m  # omitted padding is zero on every prepared record
    groups = cells(p)
    tags = {}
    for group in groups:
        for k in range(len(group) + 1):
            for subset in combinations(group, k):
                subset = tuple(sorted(subset))
                state = model.encode(subset, sum(subset[0]) if k else 0)
                for i in model.external.values():
                    state[i] ^= 1
                u = check_rows(rows, state, subset)
                assert 4*k <= u <= m
                tags[subset] = u
    assert tags[()] == 0
    assert len(tags) == 1 + sum(2**len(group)-1 for group in groups)
    assert any(tags[(e,)] not in (4, m) for group in groups for e in group)
    if p == 4:
        assert {tags[(e,)] for e in groups[p-1]} == {146}
        assert {tags[tuple(sorted(s))] for s in combinations(groups[p-1], 2)} == {198, 210, 234}
        assert {tags[(e,)] for e in groups[p-2]} == {107, 135}

    def winners(z, mu, gamma):
        def score(s):
            return gamma * len(s) * (len(s)+1)//2 - sum(z[e] for e in s) + mu * tags[s]

        def all_best(candidates):
            by_set = {s: score(s) for s in candidates}
            best = max(by_set.values())
            return frozenset(s for s in by_set if by_set[s] == best)

        prefixes = {()}
        for group in groups:
            order = sorted(group, key=z.get)
            for k in range(1, len(group)+1):
                prefixes.add(tuple(sorted(order[:k])))
        result = all_best(tags)
        assert all_best(prefixes) == result
        return result

    gamma = 8*m
    seen = set()
    probes = 0
    for orders in product(*(permutations(group) for group in groups)):
        z = {e: (i+1)*gamma for order in orders for i, e in enumerate(order)}
        tie = winners(z, 0, gamma)
        assert len(tie) == 1 + p*p
        seen.add(tie)
        # Distinct true U tags break some of the rank-face ties.
        assert winners(z, -1, gamma) == {()}
        assert winners(z, 1, gamma) == {s for s in tie if tags[s] == max(map(tags.get, tie))}
        # Tilt each prefix increment by its true tag change. All prefixes must
        # tie again in the new, independently priced display, on both sides.
        for mu in (-1, 1):
            shifted = {}
            for order in orders:
                prev = 0
                for i, e in enumerate(order):
                    now = tags[tuple(sorted(order[:i+1]))]
                    shifted[e] = z[e] + mu*(now-prev)
                    prev = now
            assert max(abs(z[e]-shifted[e]) for e in z) <= gamma//4
            assert winners(shifted, mu, gamma) == tie
        probes += 5
    assert len(seen) == prod(factorial(len(group)) for group in groups)
    extra = 0
    if p == 2:
        # Include coincident prices, negative prices and both edges of the box.
        for z in product(range(-3*gamma, 3*gamma+1, gamma), repeat=4):
            for mu in (-4, -3, 0, 3, 4):
                w = dict(zip(product(range(2), repeat=2), z))
                winners(w, mu, gamma)
                extra += 1
    print(f"p={p}, true records={len(tags)}, distinct rank faces={len(seen)}, "
          f"rank probes={probes}, grid probes={extra}")


def shifts():
    # Equalities take fixed weak sides in the traces of a small grid.
    # Each trace records a fixed weak permutation, capped gaps, reflections,
    # and the final fixed order. Test every shifted comparison on that trace.
    m = 3
    n = 3
    b = ((n-1)*(m+1)-1).bit_length()
    sides = {}
    checks = 0
    lattice = (-200, -12, -9, -8, -3, -1, 0, 1, 2, 3, 4, 7, 8, 9, 11, 12, 200)
    for mu, scores in product(range(-2, 3), product(lattice, repeat=n)):
        tau = abs(mu)
        order = tuple(sorted(range(n), key=scores.__getitem__))
        gaps = [scores[j]-scores[i] for i, j in zip(order, order[1:])]
        cap = (m+1)*tau
        cuts = tuple(g >= cap for g in gaps)
        v = [0]
        for gap in gaps:
            v.append(v[-1]+min(gap, cap))
        flags = []
        f = []
        for original in v:
            y = original
            for a in reversed(range(b+1)):
                bound = (1 << a)*tau
                assert 0 <= y <= bound
                flags.append(y > bound-y)
                y = min(y, bound-y)
            assert 0 <= 2*y <= tau
            f.append(y)
        last = tuple(sorted(range(n), key=f.__getitem__))
        trace = (mu >= 0, order, cuts, tuple(flags), last)
        pos = neg = 0
        for i, j in combinations(range(n), 2):
            for shift in range(-m, m+1):
                diff = scores[i]-scores[j]-shift*mu
                pos = 2*pos + (diff > 0)
                neg = 2*neg + (diff < 0)
                checks += 1
        all_pos, all_neg = sides.get(trace, (0, 0))
        sides[trace] = all_pos | pos, all_neg | neg
    assert all(pos & neg == 0 for pos, neg in sides.values())
    print(f"fixed traces={len(sides)}, integer-shift comparisons={checks}")


def clipping():
    # Compare every tag choice on all nonempty sets in a two-cell diagonal.
    # Height price divisible by 2m keeps both cutoffs exactly integral.
    m, gamma = 12, 48
    delta = gamma//(2*m)
    count = 0
    subsets = ((), (0,), (1,), (0, 1))
    for table in product(range(4, m+1), range(4, m+1), range(8, m+1)):
        tags = dict(zip(subsets, (0, *table)))
        for mu in (-1000, -3, -2, -1, 0, 1, 2, 3, 1000):
            eta = max(-delta, min(delta, mu))
            for z in product((-1000, 0, 48, 64, 72, 80, 96, 1000), repeat=2):
                values = {}
                for s, tag in tags.items():
                    k = len(s)
                    low = 4*k
                    base = gamma*k*(k+1)//2 - sum(z[i] for i in s)
                    scores = (mu*tag, mu*low-delta*(tag-low), mu*m-delta*(m-tag))
                    values[s] = base + max(scores)
                    trend = min(0, mu-eta)*low + max(0, mu-eta)*m
                    assert max(scores) == trend + eta*tag
                    if abs(mu) < delta:
                        assert max(scores) == scores[0]
                        assert (scores[1] == scores[0]) == (low == tag)
                        assert (scores[2] == scores[0]) == (m == tag)
                for i in (0, 1):
                    if z[i] <= z[1-i]:
                        assert max(values.values()) == max(values[()], values[i,], values[0, 1])
                count += 1
    print(f"clipped tables and prices={count}")


def path_test():
    # Verify the one-entry estimate on a few full blocks and the scaled
    # inequalities eliminating outside entries in the asymptotic example.
    for h in range(2, 9):
        p = 1 << h
        m = 1100*p
        model = Moments(p)
        rows = Rows(model)
        a = p//2 - 1
        e, f = (a, a), (a+1, a-1)
        values = []
        for s in ((e,), (f,), (e, f)):
            state = model.encode(s, p-2)
            for i in model.external.values():
                state[i] ^= 1
            u = sum(len(ids)*state[i] for i, ids in rows.copy.items())
            values.append(u)
        first, second, pair = values
        margin = min(m, 66*(h+1)**3)
        assert max(first, second, abs(pair-first), abs(pair-second)) <= margin
        assert first-second >= sum(j*(2*j-1) for j in range(1, h)) > 0
        if h >= 7:
            # Multiply the bounds from width.md by 2*first.
            assert 4*(pair-first) < first
            assert 6*first - (2*p+1)*first + 4*m < 0
            for k in (3, p):
                assert k*(k+1)*first - (k-2)*(2*p+1)*first + 4*m < 0
            print(f"p={p}, two positions, tags={values}, outside bounds strict")


if __name__ == "__main__":
    assert __debug__
    shifts()
    clipping()
    near_switch(2)
    near_switch(4)
    path_test()
