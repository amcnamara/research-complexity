"""Exact stress tests for SlqSpanning.lean. Run with assertions enabled."""
from itertools import combinations, product


def rank(rows):
    """Real rank via integer row operations on a small list of integer rows."""
    pivots = {}
    for row in rows:
        for j in sorted(pivots):
            if row[j]:
                p = pivots[j]
                row = tuple(p[j]*x - row[j]*y for x, y in zip(row, p))
        if any(row):
            i = next(k for k, x in enumerate(row) if x)
            assert i not in pivots
            pivots[i] = row
    return len(pivots)


CUBE = list(product([0, 1], repeat=3))


def deficit(rows):
    return 2**(3-rank(rows))-1


def check_halving():
    tight = 0
    for mask in range(256):
        rows = [v for i, v in enumerate(CUBE) if (mask >> i) & 1]
        before = deficit(rows)
        twice_after = 2*sum(deficit(rows + [v]) for v in CUBE)
        assert twice_after <= 8*before
        tight += twice_after == 8*before and before > 0
    assert tight > 0
    # These vectors span over the reals although their sum is zero modulo two.
    even_minor = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
    assert rank(even_minor) == 3 and all(sum(col) == 2 for col in zip(*even_minor))
    print("256 subfamilies, tight nonzero cases", tight)


def check_sharing():
    # Initial potential 63. The cost of one failed set would be 64.
    sets = [frozenset((i+j) % 9 for j in range(6)) for i in range(9)]
    assert len(set(sets)) == 9 and all(sum(i in s for s in sets) == 6 for i in range(9))

    def score(chosen):
        total = 0
        for support in sets:
            rows = [v for i, v in enumerate(chosen) if i in support]
            total += 2**len(rows)*deficit(rows)
        return total

    chosen = []
    scores = [score(chosen)]
    for _ in range(9):
        costs = [(score(chosen + [v]), v) for v in CUBE]
        assert sum(cost for cost, _ in costs) <= len(CUBE)*scores[-1]
        cost, v = min(costs)
        chosen.append(v)
        scores.append(cost)
    assert scores[0] == 63 and scores[-1] == 0
    assert all(rank([chosen[i] for i in s]) == 3 for s in sets)
    print("Shared choices on nine overlapping supports", scores)


def check_local_only():
    # Even adding negative signs allows only four nonzero directions here.
    # Every pair separately admits a basis. Joint spanning on five words fails.
    words = list(product([-1, 0, 1], repeat=2))
    pairs = list(combinations(range(5), 2))
    assert rank([(0, 1), (1, 0)]) == 2
    tested = 0
    for v in product(words, repeat=5):
        assert any(v[i][0]*v[j][1] == v[i][1]*v[j][0] for i, j in pairs)
        tested += 1
    assert tested == 59049
    print("All ten separate pairs feasible, simultaneous failures", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    check_halving()
    check_sharing()
    check_local_only()
