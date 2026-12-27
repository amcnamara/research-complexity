"""Hour eight. Exact degree-one controls for the conditional inclusive test.

All matchings are classified by the isolate count. A six-bit table records
the sentence at an isolated or nonisolated start, according as zero, one,
or at least two *other* isolates exist. Each entry uses only two names.
"""

D, Q = 1, 3
B = sum(D**j for j in range(Q + 2))
K = B + D + 2
S = 2 * B * K + 5
LIMIT = 512


def maximum(n, mask):
    best = 0
    for i in range(n % 2, n + 1, 2):
        # i isolates, n-i endpoints in (n-i)/2 disjoint edges
        isolated = int(i > 0 and bool(mask & (1 << min(2, i - 1))))
        endpoint = bool(mask & (1 << (3 + min(2, i))))
        count = i * isolated + (n - i) * endpoint
        best = max(best, min(count, n - count))
    return best


def demand(n):
    if n in (100, 101):
        return 1
    if n == 86 or (n >= 128 and n & (n - 1) == 0):
        return 2
    return (n + 1) // 2


def cutoff(f):
    s = S
    while 2 * B * f(s) + 5 > s:
        s += 1
    return s


def reduced(m, n, f, s, parity=True):
    if n <= s:
        return m[n] >= f(n)
    return m[S + int(parity and n % 2 != S % 2)] >= min(f(n), K)


def first(m, f, s, parity=True):
    return next((n for n in range(1, LIMIT + 1) if reduced(m, n, f, s, parity)), None)


def main():
    checks = late = exact_errors = 0
    functions = [demand, lambda n: 0, lambda n: n.bit_length(),
                 lambda n: 1 if n % 127 == 0 else (n + 1) // 2,
                 lambda n: 2 if n % 139 == 0 else (n + 1) // 2]
    for mask in range(64):
        m = [maximum(n, mask) for n in range(LIMIT + 1)]
        for f in functions:
            s = cutoff(f)
            assert s <= LIMIT
            yes = seen = False
            for n in range(1, LIMIT + 1):
                actual = m[n] >= f(n)
                small = reduced(m, n, f, s)
                if actual and not yes and n > s:
                    late += 1
                if m[S] < K:
                    assert actual == small
                exact_errors += actual != small
                yes |= actual
                seen |= small
                assert yes == seen
                checks += 1
    print("inclusive comparisons, late first hits, exact disagreements",
          checks, late, exact_errors)
    s = cutoff(demand)
    unique = [maximum(n, 1) for n in range(LIMIT + 1)]
    assert (S, s) == (85, 86)
    assert first(unique, demand, s) == 101
    assert first(unique, demand, s, False) == 100
    print("unique isolate, first hit with parity and without", 101, 100)
    any_isolate = [maximum(n, 7) for n in range(LIMIT + 1)]
    assert reduced(any_isolate, 87, demand, s)
    assert any_isolate[87] < demand(87)
    assert first(any_isolate, demand, s) <= s
    print("exact error at 87 after a true prefix")
    assert exact_errors and late


if __name__ == "__main__":
    main()
