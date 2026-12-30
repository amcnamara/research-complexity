"""Exact checks of the paired prices, their binary expansion and a guarded image."""

from itertools import combinations, product


def score(x, unique, last):
    ell = len(x) - 3
    selectors = [0, 1, unique]
    payload = [*range(4, len(x)), last]
    p = ell**2 + 1
    return (
        sum(p*x[i] for i in selectors)
        - sum(2*p*x[i]*x[j] for i, j in combinations(selectors, 2))
        + sum(x[i] for i in payload)
        + sum(2*x[i]*x[j] for i, j in combinations(payload, 2))
        - sum((2*a-1)*x[i]*x[j]
              for i in selectors for a, j in enumerate(payload, 1))
    )


def check(m):
    ell = m - 3
    p = ell**2 + 1
    r = 1 + (4*p-1).bit_length()
    d = [1 << b for b in range(r-1)] + [-(1 << (r-1))]
    widths = set()
    total = count = 0
    for x in product((0, 1), repeat=m):
        z = (p-1 - (2*p-2*ell+1)*(x[0]+x[1])
             - sum((2*a+1)*bit for a, bit in enumerate(x[4:], 1)))
        assert -4*p <= z < p
        y = [(z >> b) & 1 for b in range(r)]
        assert sum(a*b for a, b in zip(d, y)) == z
        frozen = sum(a*(x[2]*b-x[3]*b) for a, b in zip(d, y))
        delta = score(x, 2, 3)-score(x, 3, 2)
        assert delta == frozen
        total += delta
        widths.add(delta)
        count += sum(g*sum(x) == 0 for g in [0, 1])
    assert len(widths) >= 3
    assert total == 0 and count == (1 << m) + 1
    return 1 << m


if __name__ == "__main__":
    for a, b, c in product((0, 1), repeat=3):
        loss = a*b-2*a*c-2*b*c+3*c
        assert loss >= 0 and (loss == 0) == (a*b == c)
    print(sum(check(m) for m in range(4, 13)), "paired words passed")
