"""Exhaust arithmetic of the shared weight selector and guarded dimension guesses."""


def tree(n, g, x):
    cells = n // g + 1
    leaves = 1 << (cells - 1).bit_length()
    flags = [True]
    gates = 0
    while len(flags) < leaves:
        width = leaves // len(flags)
        high = any(f and x >= g * (i * width + width // 2) for i, f in enumerate(flags))
        low = not high
        gates += 1
        flags = [f and s for f in flags for s in (low, high)]
    assert sum(flags) == 1 and gates == (cells - 1).bit_length()
    pads = [any(flags[:1 + (n - i) // g]) for i in range(1, n + 1)]
    assert pads == [i <= n - (x // g) * g for i in range(1, n + 1)]
    return sum(pads)


def main():
    masks = configs = passing = 0
    for n in range(1, 25):
        for g in range(1, n + 2):
            for x in range(n + 1):
                p = tree(n, g, x)
                y = x + p
                assert n <= y < n + g
                assert n - g < 2 * n - y <= n
                masks += 1
                for r in range(x + 1):
                    for rank in range(r, r + n - x + 1):
                        new = r + p
                        deficit = y - new
                        dual = rank + n - new
                        assert deficit == x - r and dual == rank - r + x - x % g
                        chosen = g * (max(n - new, 0) // g)
                        assert chosen <= n and chosen <= deficit < chosen + 2 * g
                        assert 0 <= max(0, chosen - g) <= deficit
                        for q in range(0, n + 1, g):
                            t = rank + q + 2 * g
                            assert (dual >= t) == (new <= n - q - 2 * g)
                            assert (dual <= t - g) == (new >= n - q - g)
                            if q == chosen:
                                assert dual <= t - g
                            if dual < t:
                                assert deficit < q + 3 * g
                                assert q + 4 * g - max(0, q - g) <= 5 * g
                                passing += 1
                        configs += 1
    print("selector weights, rank configurations, possibly passing guesses",
          masks, configs, passing)


if __name__ == "__main__":
    main()
