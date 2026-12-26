"""Small integer controls for rank rectangles, using repetitions and ties."""

from itertools import product


def main():
    cases = common = blocked = tied = 0
    for k in range(1, 5):
        for ys in product(range(3), repeat=k):
            for ns in product(range(3), repeat=k):
                below = [sum(ys[:a]) for a in range(k)]
                above = [sum(ns[a+1:]) for a in range(k)]
                for y in range(sum(ys) + 1):
                    l = max(a for a in range(k) if below[a] <= y)
                    for z in range(sum(ns) + 1):
                        cases += 1
                        u = min(a for a in range(k) if above[a] <= z)
                        feasible = [a for a in range(k)
                                    if below[a] <= y and above[a] <= z]
                        rect = [t for t in range(k)
                                if sum(ys[:t+1]) > y and sum(ns[t+1:]) > z]
                        assert feasible == list(range(u, l+1))
                        assert rect == list(range(l, u))
                        if feasible:
                            common += 1
                            assert not rect
                            tied += (l == u and ys[l] and ns[u]) > 0
                        else:
                            blocked += 1
                            assert l < u and l in rect and l < k-1
    assert cases == common + blocked
    print("tests, common, blocked, shared-rank boundary", cases, common, blocked, tied)


if __name__ == "__main__":
    main()
