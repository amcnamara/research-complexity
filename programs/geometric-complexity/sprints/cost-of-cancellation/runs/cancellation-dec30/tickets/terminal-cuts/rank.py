"""Check the two price signs and the request scaling on small unit digraphs."""

from itertools import product
from random import Random

from traces import DELETED, LEFT, RIGHT, query, table


def support_positive(w, price, rank):
    """Use clipped nonnegative weights and one prefix rank per positive gap."""
    v = [max(0, price + min(0, a)) for a in w]
    s = sorted(v, reverse=True) + [0]
    value = sum(max(0, a) for a in w)
    for high, low in zip(s, s[1:]):
        gap = high - low
        masses = [min(gap, max(0, a - low)) for a in v]
        assert set(masses) <= {0, gap}
        mask = sum(1 << i for i, a in enumerate(masses) if a)
        value += gap * rank[mask]
    return value


def support_negative(k, w, price, tab):
    """Maximize over separations. Optional request bits can be chosen locally."""
    return max(sum(max(0, w[i]) for i, t in enumerate(trace) if t != RIGHT)
               + sum(w[k+i] + price if t == LEFT else max(0, w[k+i] + price)
                     for i, t in enumerate(trace))
               + price * (hidden + trace.count(DELETED))
               for trace, hidden in tab.items())


def check_secondary(k, tab, costs, a, b, w):
    gain = {t: sum(w[3*i + x] for i, x in enumerate(t)) for t in tab}
    scale = 1 + 2 * sum(map(abs, w))

    def base(trace):
        violations = sum((x == RIGHT and a >> i & 1) + (x == LEFT and b >> i & 1)
                         for i, x in enumerate(trace))
        return -scale * (tab[trace] + trace.count(DELETED) + (k+1)*violations)

    value = max(base(t) + gain[t] for t in tab) - max(map(base, tab))
    optimum = min(costs.values())
    assert value == max(gain[t] for t in costs if costs[t] == optimum)


def check():
    rng = Random(173)
    k, n = 3, 5
    full = (1 << k) - 1
    cases = 0
    for _ in range(24):
        arcs = [(i, j) for i, j in product(range(n), repeat=2)
                if i != j and rng.randrange(3) == 0]
        tab = table(k, n, arcs)
        rank = {}
        for a, b in product(range(1 << k), repeat=2):
            costs = query(tab, a, b, [2] * k)
            c = full ^ b
            rank[a | (c << k)] = min(costs.values()) // 2 + c.bit_count()
            check_secondary(k, tab, costs, a, b,
                            [rng.randint(-12, 12) for _ in range(3*k)])
        for price in range(-4, 5):
            for _ in range(12):
                w = [rng.randint(-4, 4) for _ in range(2*k)]
                direct = max(price*r + sum(v for i, v in enumerate(w) if x >> i & 1)
                             for x, r in rank.items())
                combined = (support_positive(w, max(price, 0), rank)
                            + support_negative(k, w, min(price, 0), tab)
                            - sum(max(0, v) for v in w))
                assert direct == combined
                cases += 1
    print(f"{cases} rank support tests, {24 * len(rank)} secondary support tests")


if __name__ == "__main__":
    check()
