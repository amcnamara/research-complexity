"""Check the one-output comparison on synthetic triples of payloads."""
from itertools import combinations, product


def first_true(size, test):
    low, high = 0, size
    while low < high:
        mid = (low + high) // 2
        if test(mid):
            high = mid
        else:
            low = mid + 1
    return low


def check(T):
    n = len(T[0])
    calls = 0

    def mixed(i, j):
        nonlocal calls
        assert 0 <= i < n and 0 <= j < n and i != j
        calls += 1
        return any(x[i] == 0 and x[j] == 1 for x in T)

    chain = [0]
    for p in range(1, n):
        lo = mixed(chain[0], p)
        hi = mixed(p, chain[-1])
        if not lo:
            chain.insert(0, p)
        elif not hi:
            chain.append(p)
        else:
            break
    else:
        p = n
    assert all(all(x[i] <= x[j] for i, j in zip(chain, chain[1:])) for x in T)
    if p < n:
        assert {x[p] for x in T} == {0, 1}
        candidates = []
        for b in (0, 1):
            def side(i):
                return mixed(p, i) if b == 0 else not mixed(i, p)
            y = [0] * n
            y[p] = b
            for i in range(p + 1, n):
                y[i] = int(side(i))
            start = first_true(p, lambda k: side(chain[k]))
            for i in chain[start:]:
                y[i] = 1
            candidates.append(tuple(y))
        assert any(x in T for x in candidates)
    else:
        # Compare to the least column only on chain positions 1,...,n-1.
        jump = 1 + first_true(n - 1, lambda k: mixed(chain[0], chain[1 + k]))
        assert jump < n
        y = [0] * n
        for i in chain[jump:]:
            y[i] = 1
        assert tuple(y) in T
    assert calls <= 2 * (n - 1) + 2 * (n - 1).bit_length()
    return p, calls


def run():
    total = 0
    for n in range(2, 7):
        seen = set()
        high = 0
        for T in combinations(product((0, 1), repeat=n), 3):
            p, q = check(T)
            seen.add(p)
            high = max(high, q)
            total += 1
        assert seen == set(range(1, n + 1))
        print("length", n, "max used", high, "bound", 2 * (n - 1) + 2 * (n - 1).bit_length())
    print("mixed chain triples", total)


if __name__ == "__main__":
    assert __debug__
    run()
