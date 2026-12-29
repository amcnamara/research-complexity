"""Finite tests of the signed identities on synthetic labels and lists."""
from collections import Counter
from itertools import product


# Terms have a bit and an individual sign. Positions distinguish duplicates.
ALPHABET = tuple(product((0, 1), (-1, 1)))
SMALL = [row for k in range(3) for row in product(ALPHABET, repeat=k)]
ROWS = SMALL + [((b, 1), (b, -1), (b, 1)) for b in (0, 1)]
ROWS += [((1, s),) * 3 for s in (-1, 1)]


def red(row):
    return sum(s for b, s in row if b)


def letters(row):
    # Constant symbol, then three slots with both branch tags per slot.
    scores = [s if b else 0 for b, s in row] + [0] * (3 - len(row))
    return [(0, 1)] + [(b, s if b else -s) for s in scores for b in (0, 1)]


CODES = {r: letters(r) for r in ROWS}


def legal(pair, row, strong):
    left, right = pair
    if left == right:
        return True
    if strong:
        return all(b == right for b, s in row) and sum(s for b, s in row) == 1
    return red(row) == right


def depth_two():
    counts, empty = Counter(), Counter()
    for leaf in product((0, 1), repeat=4):
        left, right = leaf[:2], leaf[2:]
        pairs = ((any(left), any(right)), left, right)
        allowed = [[row for row in ROWS if legal(p, row, False)] for p in pairs]
        for rows in product(*allowed):
            strict = all(legal(p, row, True) for p, row in zip(pairs, rows))
            counts["all"] += 1
            counts["strong"] += strict
            # Expand the actual fixed-length codes, including zero scores.
            total = 0
            for b, s in CODES[rows[0]]:
                for c, t in CODES[rows[1 + b]]:
                    total += s * t * leaf[2 * b + c]
            assert total == int(any(leaf))
            if strict:
                seen = {bool(row) for p, row in zip(pairs, rows) if not any(p)}
                if seen:
                    empty["mixed" if len(seen) == 2 else "covered" if True in seen
                          else "absent"] += 1
    assert set(empty) == {"absent", "covered", "mixed"}
    print("depth-two trees", dict(counts), "strong trees with dead nodes", dict(empty))


def control():
    # Nonuniform behaviour within one live tree. Nodes 0 and 10 have
    # equal children, as do the two dead children under 0.
    leaf = (0, 0, 0, 0, 0, 0, 1, 0)
    rows = {
        (): ((1, 1),), (0,): ((1, 1),) * 3, (1,): ((1, 1),),
        (0, 0): (), (0, 1): ((0, -1), (0, 1)),
        (1, 0): ((1, -1),) * 3, (1, 1): ((0, 1),),
    }
    total = 0
    for i, a in CODES[rows[()]]:
        for j, b in CODES[rows[i,]]:
            for k, c in CODES[rows[i, j]]:
                total += a * b * c * leaf[4 * i + 2 * j + k]
    assert total == 1
    # Two invalid shortcuts. Neither policy is constrained at these nodes.
    assert red(rows[0,]) == 3  # cannot use the red count alone on a dead pair
    both_live = ()
    assert sum(s for b, s in both_live) == 0  # raw normalization would lose a live node
    for x, y in product((0, 1), repeat=2):
        for a in (0, 1, -10**80, 10**80):
            if x == y or a == y:
                assert (1 - a) * x + a * y == (x | y)
    # If an unrelated argument only works under consistent replies,
    # uncached affine weights on two occurrences need not be valid.
    a = 2
    v = (1 - a, a)
    assert all((b ^ b) == 0 for b in (0, 1))
    assert sum((i ^ j) * v[i] * v[j] for i, j in product(range(2), repeat=2)) == -4
    print("mixed policy, two invalid shortcuts and repeated-query control checked")


def expand_indicator(value, noise):
    return ([1] if value else []) + [-1, 1] * noise


def complement(terms):
    return [1] + [-s for s in terms]


def group(s, p, q, e):
    return [s] + [u * v * w for u, v, w in product(p, complement(q), complement([s] + e))]


def policies():
    counts = Counter()
    for bits in product((0, 1), repeat=2):
        singleton = sum(bits) == 1
        for k in range(4):
            for old in product(ALPHABET, repeat=k):
                if singleton and (not old or not all(bits[b] for b, s in old)):
                    continue
                for noise in product(range(2), repeat=3):
                    projected = []
                    for j, (b, s) in enumerate(old):
                        earlier = any(c == b for c, t in old[:j])
                        signals = (bits[b], bits[1 - b], earlier)
                        lists = [expand_indicator(t, a) for t, a in zip(signals, noise)]
                        terms = group(s, *lists)
                        assert terms[0] == s and set(terms) <= {-1, 1}
                        projected.append(sum(terms))
                        if singleton:
                            assert projected[-1] == int(not earlier)
                        else:
                            assert projected[-1] == s
                    if singleton:
                        assert sum(projected) == 1
                    assert len(projected) == len(old)
                    counts[bits] += 1
    print("policy cases by support flags", dict(counts))


if __name__ == "__main__":
    depth_two()
    control()
    policies()
