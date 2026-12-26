"""Direct Walsh reconstructions and transcript sums on seven labels."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path
import sys

from hierarchy import build, rank_value
from fresh import scan

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-completions"))
from completions import walsh


m, k, K = 7, 2, 3
U = tuple(range(m))
S = frozenset((4, 5, 6))
laws = build(m, k, m)
pairs = [p for p in combinations(U, 2) if not S.isdisjoint(p)]
bits = {p: 1 << i for i, p in enumerate(pairs)}
n = 1 << len(pairs)
orders = [(row, sum(bit for (i, j), bit in bits.items() if row[i] > row[j]))
          for row in permutations(U)]
scale = factorial(m)


def masks(original):
    mask = original
    while True:
        yield mask
        if not mask:
            return
        mask = (mask-1) & original


def basis(A):
    law = laws[len(A)]
    values = [0]*n
    for row, mask in orders:
        values[mask] += law.get(tuple(sorted(row[x] for x in A)), 0)
    walsh(values)
    return values


def direct(A, forced, loss, signs):
    # First-principles value of signed literals in units of m!.
    law = laws[len(A)]
    return sum(law.get(tuple(sorted(row[x] for x in A)), 0) *
               (-1)**((signs & (mask ^ loss)).bit_count())
               for row, mask in orders if ((mask ^ loss) & forced) == 0)



@cache
def coefficient(a):
    # These are slot counts under ordinary rank weights, without using
    # the signed step expansion of the subcube being checked.
    return rank_value(laws, m, a, tuple(range(len(a))))


def check_steps(A, z, forced, loss, signs, before, after):
    """Reconstruct both sides of (41) using the individual insertion errors."""
    assert z not in A
    outside = [z]+sorted(set(U)-A-{z})
    old = new = 0
    for pi in permutations(sorted(A)):
        i = len(A)+1
        pos = {x: j for j, x in enumerate(pi)}
        internal = 1
        gaps = {x: [1]*i for x in outside}
        for (x, y), bit in bits.items():
            if not bit & (forced | signs):
                continue
            if bit & loss:
                x, y = y, x
            bad = -1 if bit & signs else 0
            if x in A and y in A:
                if pos[x] > pos[y]:
                    internal *= bad
            elif x in A:
                for g in range(pos[x]+1):
                    gaps[y][g] *= bad
            else:
                for g in range(pos[y]+1, i):
                    gaps[x][g] *= bad
        if not internal:
            continue
        terms = []
        for x in outside:
            f = gaps[x]
            diff = [f[0]]+[v-u for u, v in zip(f, f[1:])]
            terms.append([(j, c) for j, c in enumerate(diff) if c])
        for choice in product(*terms):
            weight = internal*prod(c for _, c in choice)
            r = choice[0][0]
            other = [j for j, _ in choice[1:]]
            a = tuple(1+other.count(b) for b in range(1, i))
            left = coefficient(tuple(w+(r == j+1) for j, w in enumerate(a)))
            added = err = 0
            for j in range(r, i):
                value = coefficient(a[:j]+(1,)+a[j:])
                l = coefficient(tuple(w+(j == b+1) for b, w in enumerate(a)))
                right = (coefficient(tuple(w+(j == b) for b, w in enumerate(a)))
                         if j < len(a) else 0)
                e = value-l+right
                if i <= k:
                    assert e == 0
                added += value
                err += e
            assert added == left+err
            old += weight*left
            new += weight*added
    assert scale*old == before and scale*new == after


def main():
    covers = {S: basis(S)}
    grouped = Counter()
    proj, greedy = [0]*n, [0]*n
    over = different = 0
    for f in range(n):
        F = {p for p, bit in bits.items() if bit & f}
        seen, vertices, selected, _ = scan(U, F)
        D = frozenset(selected)
        assert len(D) <= K and len(vertices) <= 4*len(D)
        assert all(not D.isdisjoint(e) for e in F)
        if D not in covers:
            covers[D] = basis(D)
        # Every mask is evaluated under a single minimum cover. No
        # assumption of equality between two covers above k.
        proj[f] = covers[D][f]
        if len(D) <= k:
            # Check all supplied covers of size <=k by brute force.
            for i in range(len(D), k+1):
                for aa in combinations(U, i):
                    A = frozenset(aa)
                    if all(not A.isdisjoint(e) for e in F):
                        if A not in covers:
                            covers[A] = basis(A)
                        assert proj[f] == covers[A][f]
        if proj[f] != covers[S][f]:
            different += 1
        known = sum(bits.get(e, 0) for e in seen)
        grouped[D, known & f, n-1-known] += 1

        # Separate alternative cover. Only the star check needs a
        # guarantee of exactness for this one.
        ends = set()
        for pair in sorted(F):
            if ends.isdisjoint(pair):
                ends.update(pair)
        E = frozenset(ends)
        if E not in covers:
            covers[E] = basis(E)
        greedy[f] = covers[E][f]
        over += proj[f] != greedy[f]

    # Every orientation of the supplied three rows at once.
    ordered = covers[S].copy()
    for values in (ordered, proj, greedy):
        assert values[0] == scale
        for v in S:
            star = sum(x for p, x in bits.items() if v in p)
            losses = sum(x for (i, j), x in bits.items() if j == v)
            assert sum(values[f]*(-1)**((f & losses).bit_count()) for f in masks(star)) == 0
        walsh(values)

    # Find all full cells exhibiting a visible triangle, including a third
    # vertex outside S. The rows themselves may be in transitive order.
    triangles = []
    for x, y, z in combinations(U, 3):
        if len(S.intersection((x, y, z))) < 2:
            continue
        cyc = bits[x, y] | bits[y, z] | bits[x, z]
        triangles.extend(((cyc, bits[x, z]), (cyc, bits[x, y] | bits[y, z])))
    bad = [z for z in range(n) if any(z & h == b for h, b in triangles)]
    assert all(ordered[z] == 0 for z in bad)
    assert different and over
    peak = max(bad, key=lambda z: abs(proj[z]))
    assert proj[peak] != 0
    print("masks, records, cover changes, alternative changes", n, len(grouped), different, over)
    print("cells with triangles, peak exact, peak alternative", len(bad),
          Q(abs(proj[peak]), n*scale), Q(max(abs(greedy[z]) for z in bad), n*scale))

    # For this extremal full orientation, undo the transcript expansion and
    # compare each single mark change to a direct enumeration of orders.
    total = total_on_S = samples = changed = unread_cases = 0
    for (D, signs, unread), count in grouped.items():
        assert count == 1 << unread.bit_count()
        assert not any(D.isdisjoint(e) and (signs | unread) & bit for e, bit in bits.items())
        unread_cases += bool(unread)

        def value(A):
            raw = sum(covers[A][signs | u]*(-1)**(((signs | u) & peak).bit_count())
                      for u in masks(unread))
            assert raw % count == 0
            return raw//count

        total += count*value(D)
        total_on_S += count*value(S)
        if (samples < 50 and D != S and unread) or (samples < 65 and value(D) != value(S)):
            for A in (D, S):
                path = A
                before = value(A)
                assert before == direct(A, unread, peak, signs)
                for new in sorted((D | S)-A):
                    extended = path | {new}
                    if extended not in covers:
                        covers[extended] = basis(extended)
                    after = value(extended)
                    assert after == direct(extended, unread, peak, signs)
                    check_steps(path, new, unread, peak, signs, before, after)
                    if len(extended) <= k:
                        assert after == before
                    changed += after != before
                    path, before = extended, after
                assert path == D | S
            samples += 1
    assert total == proj[peak] and total_on_S == 0
    assert samples and changed and unread_cases
    print("unread records, paths sampled, nonzero changes", unread_cases, samples, changed)


if __name__ == "__main__":
    main()
