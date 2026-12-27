"""Compare the unary tests with the actual two-list construction of a half-graph."""
from itertools import permutations
from math import factorial


def encode(rows, cols):
    """Both lists contain exactly the zero-based labels of their respective sides."""
    m = len(rows)
    return sum(1 << (m*x+y) for i, x in enumerate(rows) for y in cols[:i+1])


def check(m, k):
    expected = {}
    if m == k:
        for rows in permutations(range(m)):
            for cols in permutations(range(k)):
                code = encode(rows, cols)
                assert code not in expected
                expected[code] = rows, cols

    X, Y = range(m), range(k)
    passed = 0
    for code in range(1 << (m*k)):
        def edge(x, y):
            return (code >> (k*x+y)) & 1

        if not (all(any(edge(x, y) for y in Y) for x in X) and
                all(any(edge(x, y) for x in X) for y in Y)):
            assert code not in expected
            continue

        # A column pin must see a distinguishing row for each different column.
        if any(u != v and not any(edge(x, u) != edge(x, v) for x in X)
               for u in Y for v in Y):
            assert code not in expected
            continue

        for a in X:
            included = {x for x in X if all(not edge(x, y) or edge(a, y) for y in Y)}
            includes = {x for x in X if all(not edge(a, y) or edge(x, y) for y in Y)}
            if included & includes != {a} or included | includes != set(X):
                break
        else:
            passed += 1
            rows, cols = expected[code]
            for i, a in enumerate(rows):
                prior = {x for x in X if x != a and all(
                    not edge(x, y) or edge(a, y) for y in Y)}
                later = {x for x in X if x != a and all(
                    not edge(a, y) or edge(x, y) for y in Y)}
                # These inner tests forget the current outer row.
                common = {y for y in Y if all(edge(x, y) for x in later)}
                used = {y for y in Y if any(edge(x, y) for x in prior)}
                succ = [x for x in later if all(not edge(x, y) or y in common for y in Y)]
                pred = [x for x in prior if all(edge(x, y) for y in used)]
                new = [y for y in Y if edge(a, y) and y not in used]
                assert prior == set(rows[:i]) and later == set(rows[i+1:])
                assert succ == list(rows[i+1:i+2])
                assert pred == list(rows[max(i-1, 0):i])
                assert new == [cols[i]]
            continue
        assert code not in expected
    assert len(expected) == passed == (factorial(m)**2 if m == k else 0)
    return passed


if __name__ == "__main__":
    total = 0
    for m in range(1, 5):
        counts = [check(m, k) for k in range(1, 5)]
        total += sum(1 << (m*k) for k in range(1, 5))
        print(m, "rows, 1 through 4 columns", counts)
    print("matrices checked", total)
