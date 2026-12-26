"""Exact small tests of the rank, character and triangle identities."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, perm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-peak"))
import gaps


def rank_laws(m, k):
    coeff = {(m,): 1}
    laws = [{(): 1}]
    for t in range(1, k + 1):
        width = (m >> k) << (k - t)
        coeff = gaps.step(coeff, t, width, m)
        for alpha, c in coeff.items():
            assert abs(c) * prod(map(factorial, alpha)) <= 2**t * factorial(m)
        law = gaps.ordinary(coeff)
        gaps.check(laws[-1], law, t, width, m)
        laws.append(law)
    return laws


def slots(r, n):
    return tuple(y - x - 1 for x, y in zip((-1,) + r, r + (n,)))


def check_order(m, k, law):
    # h specified labels in a fixed order with marked positions 'mark'.
    def count(h, mark):
        need = slots(mark, h)
        return sum(w * prod(comb(a, b) for a, b in zip(slots(r, m), need))
                   for r, w in law.items())
    end = k * (m >> k)
    tests = 0
    for h in range(k, end + 1):
        for mark in combinations(range(h), k):
            assert count(h, mark) == comb(m, h)
            tests += 1
    first = tuple(range(k))
    ratio = Q(count(end+1, first), comb(m, end+1))
    assert ratio != 1  # fails immediately beyond the certified range
    print(f"m={m} k={k} order cases={tests}, first {k} marked at h={end+1}: ratio={ratio}")


def check_cycle(m, k, laws):
    @cache
    def wins(h):
        # Direct rank count with all len(h) centers marked, even inactive ones.
        total = 0
        for ranks, weight in laws[len(h)].items():
            for order in permutations(h):
                ways, used = 1, 0
                for x, size in reversed(list(zip(ranks, order))):
                    ways *= perm(max(0, m-x-1-used), size)
                    used += size+1
                total += weight * ways
        return Q(total, perm(m, len(h)+sum(h)))

    @cache
    def signs(h):
        # Products of all the comparison signs, not star indicators.
        return sum((-1)**(sum(h)-sum(z)) * 2**sum(z)
                   * prod(comb(i, j) for i, j in zip(h, z)) * wins(z)
                   for z in product(*(range(i+1) for i in h)))

    def fourier(h):
        total = Q(0)
        for z in product(*(range(i+1) for i in h)):
            a = tuple(i for i in z if i)
            if len(a) > k:
                continue
            moment = signs(a)
            # One edge adds one star. For two edges the shared vertex
            # has one incoming edge, so the sign is reversed. The full
            # triple either exceeds the cutoff or has odd parity.
            if len(a) < k:
                moment += 3 * signs(a + (1,)) - 3 * signs(a + (2,))
            total += prod(comb(i, j) for i, j in zip(h, z)) * moment
        return total / 2**(3+sum(h))

    def centered(h):
        total = Q(0)
        for bits in product((0, 1), repeat=k):
            selected = tuple(b*i for b, i in zip(bits, h))
            total += (-1)**(k-sum(bits)) * wins(selected) / 2**(sum(h)-sum(selected))
        return total

    def rhs(h, uniform):
        total = Q(0)
        for I in combinations(range(len(h)), k):
            group = tuple(h[i] for i in I)
            if uniform:
                term = prod(Q(1, j+1) - Q(1, 2**j) for j in group)
            else:
                term = centered(group)
            total += term / 2**(3+sum(h)-sum(group))
        return total

    tested, changed = 0, []
    for u in range(4):
        for h in combinations_with_replacement(range(11), u):
            if u + sum(h) + 3 > m:
                continue
            value = fourier(h)
            assert value == rhs(h, False)
            if value != rhs(h, True):
                assert sum(h) + k > k * (m >> k)
                changed.append((sum(h), len(h), h, value, rhs(h, True)))
            tested += 1
    print(f"m={m} k={k} cycle cases={tested} nonuniform={len(changed)}")
    if k == 2:
        assert fourier((2, 2)) == Q(1, 1152)
        assert changed
        _, _, pattern, signed, uniform = min(changed)
        print(f"  first change {pattern}: signed={signed} uniform={uniform}")


if __name__ == "__main__":
    for m, k in [(8, 1), (20, 2), (21, 2), (23, 2)]:
        laws = rank_laws(m, k)
        check_order(m, k, laws[-1])
        check_cycle(m, k, laws)
