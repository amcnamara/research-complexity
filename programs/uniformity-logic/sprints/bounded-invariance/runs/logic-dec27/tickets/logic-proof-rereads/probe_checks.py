"""Finite checks of transcript merging and the two diagonal choices.
All paths and geometric bounds are supplied. No search over graphs for a clique.
"""

from fractions import Fraction
from itertools import combinations, product


def overlap_checks():
    # Absent, negative and positive requirements on the three possible pairs.
    vertices = tuple(range(3))
    pairs = tuple(combinations(vertices, 2))
    logs = [dict(zip(pairs, v)) for v in product((-1, 0, 1), repeat=len(pairs))]
    ok = collision = incompatible = 0
    for flags in product((False, True), repeat=len(vertices)):
        fixed = {x for x in vertices if flags[x]}
        for left, right in product(logs, repeat=2):
            if any(log[e] == 0 and set(e) <= fixed for e in pairs for log in (left, right)):
                incompatible += 1
                continue
            if any((set(e) & set(g)) - fixed
                   for a, b in ((left, right), (right, left))
                   for e in pairs if a[e] == 1
                   for g in pairs if b[g] != -1):
                collision += 1
                continue
            assert all({left[e], right[e]} != {0, 1} for e in pairs)
            # Test the outside-edge conclusion on a supplied full triple.
            if all(1 in (left[e], right[e]) for e in pairs):
                outside = [e for e in pairs if set(e).isdisjoint(fixed)]
                assert any(all(log[e] == 1 for e in outside) for log in (left, right))
            ok += 1
    assert ok + collision + incompatible == 8 * 27**2
    return ok, collision, incompatible


def partition_and_marginals():
    # k=3, K=4, w=1. This checks the sampler, not the asymptotic thresholds.
    domain = list(product(range(4), repeat=3))
    # Midpoint state 1 is rare in one experiment and biased in the other.
    for cut in (lambda x: x == (0, 0, 0), lambda x: x[1] == 2 or x[0] == 1):
        blocks, leftovers = [], []
        for status in (False, True):
            remain = [x for x in domain if cut(x) == status]
            while len(remain) >= len(domain) // 8:
                block, fixed = remain[:], {}
                while True:
                    frequent = [(i, v) for i in range(3) if i not in fixed
                                for v in range(4)
                                if 2 * sum(x[i] == v for x in block) > len(block)]
                    if not frequent:
                        break
                    i, v = frequent[0]
                    fixed[i] = v
                    block = [x for x in block if x[i] == v]
                assert len(block) * (2**len(fixed)) >= len(domain) // 8
                assert all(x[i] == v for i, v in fixed.items() for x in block)
                blocks.append(block)
                remain = [x for x in remain if x not in block]
            leftovers.extend(remain)
        assert len(leftovers) <= len(domain) // 4
        weights = {(x, x): Fraction(1, len(domain)) for x in leftovers}
        for block in blocks:
            for x, y in product(block, repeat=2):
                assert cut(x) == cut(y)
                weights[x, y] = Fraction(1, len(domain) * len(block))
        for side in (0, 1):
            for value in domain:
                assert sum(prob for pair, prob in weights.items()
                           if pair[side] == value) == Fraction(1, len(domain))
    return len(domain)


def scales():
    # Check the sufficient inequalities at explicit scales in exponent form.
    count = 0
    for exponent in (1, 2, 7, 31, 4096):
        a = 16 * exponent + 512
        s, r = a*a, exponent*a
        d = r+2
        w = (r+10)**6
        bound = 2 + d*(w+2*s)
        assert s >= 3*d + 4
        assert (2 + d*bound).bit_length() <= a
        # p=2^r, J=2*p^3, K=2^(2s)
        assert 1 + 4*r < 2*s and 3 + 3*r < 2*s
        assert 2*d + 3 < s
        count += 1
    return count


def diagonal():
    # Each fixed target encounters one challenge for every translator.
    # True denotes exact text on the empty row. An exact match leaves a
    # false output after adding a hidden bit. Later stages use disjoint rows.
    counts = [0, 0]
    for outcomes in product((False, True), repeat=8):
        marked, matches, legal = [], [], []
        for j, exact in enumerate(outcomes):
            row = tuple(range(32))
            direct = {j, (j+1) % 32}
            summary_sensitive = {j+8, j+16}
            hidden = next(y for y in row if y not in direct | summary_sensitive)
            before = set()
            after = {hidden} if exact else set()
            assert before & direct == after & direct
            assert before & summary_sensitive == after & summary_sensitive
            marked.append(bool(after))
            matches.append(exact)
            legal.append(not after)
        sound_target_possible = all(not (a and b) for a, b in zip(marked, matches))
        if sound_target_possible:
            assert all(legal) and not any(matches)
            counts[0] += 1
        else:
            assert any(match and not good for match, good in zip(matches, legal))
            counts[1] += 1
    return counts


if __name__ == "__main__":
    print("merge cases (passed, collision, fixed disagreement)", overlap_checks())
    print("marginals per side per trial", partition_and_marginals())
    print("sufficient scale examples", scales())
    print("abstract schedules (all mismatches, target falsified)", diagonal())
