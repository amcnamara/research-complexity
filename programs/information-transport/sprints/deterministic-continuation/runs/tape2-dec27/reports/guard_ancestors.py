"""Check pure-ancestor gate counts on four-gate binary dependency graphs."""


def test(t):
    count = tight = 0
    def visit(cones, pure, seen, touched):
        nonlocal count, tight
        n = len(cones)
        if n == t + 5:
            if cones[-1] == (1 << (t + 1)) - 1:
                count += 1
                lost = (seen[-1] & touched).bit_count()
                assert lost >= t
                tight += lost == t
            return
        for i in range(n):
            for j in range(i + 1):
                visit(cones + [cones[i] | cones[j]], pure + [pure[i] and pure[j]],
                      seen + [seen[i] | seen[j] | (1 << n)],
                      touched | (int(pure[i] or pure[j]) << n))
    visit([1 << i for i in range(t+1)], [True]*t+[False], [0]*(t+1), 0)
    return count, tight


if __name__ == "__main__":
    results = [test(t) for t in (1, 2, 3)]
    assert results == [(1566, 833), (2781, 1595), (1368, 1008)]
    print(results)
