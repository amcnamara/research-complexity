"""Two exact finite controls for the signed CNF cover argument."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod


def exchange():
    # Inside the p interval, outside the asymptotic parameter regime.
    m, k, p = 257, 7, 9
    S = frozenset([0, 1, 4, 9])
    B = frozenset([110, 129])
    R = frozenset([15, 22, 43, 64, 70, 98, 107, 116, 126, 189, 192, 205, 235, 249])
    P = B | R
    assert 16*p <= m <= 32*p and len(B) == p-k and len(R) == 2*k
    assert B.isdisjoint(R | S)
    # An image in this universe must start with three values in it.
    # Three evaluations parametrize degree < 3 by finite differences.
    universe = P | S
    images = Counter()
    for a, b, c in product(universe, repeat=3):
        W = frozenset((a+i*(b-a)+i*(i-1)//2*(c-2*b+a)) % m for i in range(k))
        if 2*len(W) >= k and W <= universe:
            images[W] += 1
    assert images == {S: 1, frozenset([0, 1, 43, 129]): 2,
                      frozenset([1, 9, 107, 205]): 2}

    def win(A):
        assert A <= universe
        return any(T <= A for T in images)

    # A required winner. The particular insertion can repair the deletion.
    X = B | S | {15, 22, 64}
    assert len(X) == p and win(X) and not win(X-{4})
    assert 43 in R-X and win((X-{4}) | {43})
    missing = min(len(T-P) for T in images)
    assert missing == 2
    tested = winners = 0
    for W in images:
        K = W-P
        if len(K) != missing:
            continue
        for extra in combinations(sorted(R-W), k-len(W-B)):
            X = B | W | set(extra)
            assert X-(R | S) == B and len(X) == p and win(X)
            assert len(R-X) >= k
            winners += 1
            for v in K:
                assert not win(X-{v})
                for w in R-X:
                    Y = (X-{v}) | {w}
                    assert len(Y) == p and Y-(R | S) == B
                    assert W-Y == {v} and not win(Y)
                    tested += 1
    return len(universe)**3, winners, tested


def encode(formula, live, x, answers, target):
    state = list(x)
    for i in live:
        state[i] = None
    y = list(x)
    queries, blocks = [], []
    while len(queries) < target:
        clause = next((C for C in formula if all(state[i] != a for i, a in C)), ())
        block = []
        for j, (i, a) in enumerate(clause):
            if state[i] is None:
                y[i] = 1-a
                state[i] = answers[i]
                block.append((j, state[i]))
                queries.append(i)
        if not block:
            return
        blocks.append(tuple(block))
    return (tuple(y), tuple(blocks)), queries


def decode(formula, code):
    y, blocks = code
    word = list(y)
    queries = []
    for block in blocks:
        clause = next(C for C in formula if all(word[i] != a for i, a in C))
        for ordinal, answer in block:
            i, _ = clause[ordinal]
            word[i] = answer
            queries.append(i)
    return queries


def replay():
    bits = range(6)
    full = frozenset(bits)
    mass = Counter({frozenset(): 3, full: 1})
    for i in bits:
        for r in (2, 3):
            mass[frozenset((i+j) % 6 for j in range(r))] += 1
    # q = 1/2 to order four. At order five the full mask costs too much.
    total = sum(mass.values())
    assert total == 16
    for r in range(5):
        for J in combinations(bits, r):
            assert 2**r * sum(mass[T] for T in mass if set(J) <= T) <= total
    assert 2**5 * mass[full] > total

    supports = [((0,), (0, 1, 2), (2, 3, 4), (4, 5)),
                ((0, 1), (1, 2), (3, 4), (4, 5))]
    target, limit = 2, 3
    formulas = codes = overshoots = collisions = 0
    for shape, pattern in product(supports, product((0, 1), repeat=6)):
        formula = [tuple((i, pattern[i] ^ (j % 2)) for i in C)
                   for j, C in enumerate(shape)]
        formulas += 1
        groups = defaultdict(set)
        for live in mass:
            if any(len(live.intersection(C)) >= limit for C in shape):
                continue
            for x in product((0, 1), repeat=6):
                for vals in product((0, 1), repeat=len(live)):
                    answers = dict(zip(sorted(live), vals))
                    hit = encode(formula, live, x, answers, target)
                    if hit is None:
                        continue
                    code, queried = hit
                    assert target <= len(queried) <= target+limit-1
                    assert len(set(queried)) == len(queried) and set(queried) <= live
                    assert decode(formula, code) == queried
                    # Count each input only once for a given record.
                    groups[code].add((live, x))

        for code, sources in groups.items():
            y, _ = code
            J = frozenset(decode(formula, code))
            r = len(J)
            codes += 1
            overshoots += r > target
            collisions += (len({T for T, x in sources}) > 1
                           and len({x for T, x in sources}) > 1)
            assert all(J <= T and all(x[i] == y[i] for i in full-J)
                       for T, x in sources)
            # Multiply both sides by total*d^6 and then 2^r.
            for d in (16, 32, 64):
                lhs = sum(mass[T]*prod(1 if v else d-1 for v in x)
                          for T, x in sources)
                rhs = total*d**r*prod(1 if y[i] else d-1 for i in full-J)
                assert 2**r * lhs <= rhs
    assert overshoots and collisions
    return formulas, codes, overshoots, collisions


if __name__ == "__main__":
    print("triples, padded choices, exchanges", *exchange())
    print("formulas, codes, overshoots, collisions", *replay())
