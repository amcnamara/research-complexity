"""Deterministic finite tests for the common-pair multiplicity comparison."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, gcd


def subsets(seq):
    seq = tuple(seq)
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def answers(blocks, active):
    zero = (None, 0)
    succ, pred = {}, {}
    for w in [None, *blocks]:
        for j in (0, 1):
            if w is None or active(w):
                succ[w, j] = w, 1
                pred[w, j] = w, 0
            else:
                succ[w, j] = pred[w, j] = w, 1 - j
    assert pred[zero] == zero != succ[zero] and pred[succ[zero]] == zero
    data = {}
    for x in succ:
        sign = int(succ[pred[x]] == x) - int(pred[succ[x]] == x)
        if x != zero and sign:
            data[x] = sign, succ[x], pred[x], succ[pred[x]], pred[succ[x]]
    return data


def instances():
    cases = Counter()
    for n in range(4):
        base = range(1 << n)
        snapshots = {}
        for row in subsets(base):
            r = len(row)
            left = answers(base, row.__contains__)
            right = answers(combinations(base, 4), lambda t: set(t) <= set(row))
            for b, port in product((0, 1), repeat=2):
                lc = {v: b if v[0] is not None and v[1] == port else 1 - b for v in left}
                rc = {v: b if v[0] is None else 1 - b for v in right}
                pairs = {(x, y): left[x][0] * right[y][0]
                         for x, y in product(left, right) if lc[x] == rc[y]}
                own = {w: sign for w, sign in pairs.items() if lc[w[0]] == b}
                assert own == {((i, port), (None, 1)): 2 * port - 1 for i in row}
                assert len(pairs) - len(own) == 2 * (r + 1) * comb(r, 4)
                labels = {lc[x] for x, y in pairs}
                assert labels == ({0, 1} if r > 3 else {b} if r else set())
                for x, y in own:
                    key = b, x, y
                    local = left[x], right[y], lc[x], rc[y]
                    assert snapshots.setdefault(key, local) == local
                if 1 <= r <= 3:
                    totals = []
                    for t, sign in enumerate(own.values()):
                        tags = [sign] + [1] * (1 - sign) + [-1] * t + [1] * comb(t, 2)
                        assert len(tags) <= 6
                        if r == 1:
                            assert len(tags) == (1 if port else 3)
                        totals.append(sum(tags))
                    assert sum(totals) == 1
                cases[r] += 1
    print("Graph cases by mark count", sorted(cases.items()))


def power(m):
    return max(maximal(p, m) for p in range(2, m + 1)
               if m % p == 0 and all(p % x for x in range(2, p)))


def maximal(p, m):
    v = p
    while m % (p * v) == 0:
        v *= p
    return v


def layers():
    for m in range(2, 513):
        s = power(m)
        ell = next(x for x in range(2, s + 1) if s % x == 0)
        assert all(comb(m + s - 1 - d, s - 1) % ell == int(d == 0)
                   for d in range(s))
        assert gcd(*(comb(m, j) for j in range(1, s + 1))) == 1
        assert gcd(*(comb(m, j) for j in range(1, s))) > 1
    print("Modular obstruction and coefficient gcd through 512")


def block_slots(row, i, sign, m, q, coefficients):
    s = len(coefficients)
    width = q // (s - 1)
    # Canonical rank names. Only the first m earlier marks of each block.
    choices = []
    for a in range(0, i, width):
        hits = [z for z in range(a, min(a + width, i)) if z in row]
        choices.extend((a, k) for k in range(min(m, len(hits))))
    signs = [sign, -sign]
    for count, coeff in enumerate(coefficients):
        for code in combinations(choices, count):
            reads = sum(min(width, i - a) for a in {b for b, _ in code})
            assert reads <= q
            signs.extend([1 if coeff > 0 else -1] * abs(coeff))
    return signs


def blocks():
    cases = 0
    for m, coeffs, cap in [(2, [1, -1], True), (3, [1, -1, 1], True),
                          (6, [1, 1, -1], False), (6, [1, -1, 1, -1, 1, -1], True)]:
        for q in (len(coeffs) - 1, 3 * (len(coeffs) - 1), 8 * (len(coeffs) - 1)):
            for row in subsets(range(9)):
                for sign in (-1, 1):
                    lists = [block_slots(row, i, sign, m, q, coeffs) for i in row]
                    assert all(words[0] == sign for words in lists)
                    if len(row) == m or cap and 1 <= len(row) <= m:
                        assert sum(map(sum, lists)) == 1
                    cases += 1
    print("Block constructions including clipped ranks", cases)


def charge():
    checks = 0
    for q in range(1, 21):
        for n in (8 * q + 1, 8 * q + 2, 10 * q + 1, 64 * q + 1):
            b = (n - 1) // (2 * q)
            for positives in range(min(2, q) + 1):
                for negatives in range(q - positives + 1):
                    probability = Fraction(comb(n - 1 - positives - negatives, b - positives),
                                           comb(n - 1, b))
                    assert probability >= Fraction(1, 2 * (4 * q) ** positives)
                    charge_count = comb(negatives, 2 - positives)
                    assert charge_count <= 32 * q * q * probability
                    checks += 1
    print("Hypergeometric leaf estimates", checks)


def orders():
    """Condition on a single completed world in a scaled dependent two-block model."""
    names = range(4)
    orders4 = list(permutations(names))
    checked = 0
    for row in combinations(range(5), 3):
        groups = defaultdict(Counter)
        for first, second in product(orders4, repeat=2):
            lo = frozenset(first[:2 + int(0 in row)])
            hi = frozenset(second[:2 + int((0 in lo) != (2 in lo))])
            # The observer sees the membership sets, not their permutations.
            groups[lo, hi][first[2], second[2]] += 1
        for (lo, hi), counts in groups.items():
            eligible = [set(names) - block if len(block) == 2 else block for block in (lo, hi)]
            assert set(counts) == set(product(*eligible))
            assert len(set(counts.values())) == 1
            checked += 1
    print("Conditional pivot distributions in two dependent blocks", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    instances()
    layers()
    blocks()
    charge()
    orders()
