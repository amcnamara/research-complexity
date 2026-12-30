"""Exact arithmetic on the two-payment face. Run with Python 3.11 or later."""
from fractions import Fraction as F
from itertools import product

L = F(127, 128)
A = L / 2
P = 5
WORDS = list(product(range(2), repeat=6))
ZERO = (0,) * 9
PLUS = (1, 1, 0, 0, 0, 0, 0, 0, 0)
MINUS = (0, 0, 1, 1, 0, 0, 0, 0, 0)
INWARD = (1, 0, 1, 0, 0, 0, 0, 0, 0)
EXTRA = ((0, 0), (A, 0), (-A, 0), (A, L), (-A, L))


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def mix(u, v, t):
    return tuple((1-t)*x+t*y for x, y in zip(u, v, strict=True))


def unit(index):
    return tuple(int(i == index) for i in range(len(ZERO)))


def loss(x, y, word):
    """Evaluate the unshifted word directly from the allocation prices."""
    i, j, s, t, u, v = word
    # First selector pays off-diagonal edges to the later group.
    left = s*y + t*(L+A+x)
    right = u*(L-y) + v*(L+A-x)
    score = P*(1-(i+j-1)**2) + L*(s+t)*(u+v)
    score -= i*(left+right) + j*2*L*(u+v)
    return P-score


def row(x, y, eps):
    if not x:
        bottom, top = unit(4), INWARD
    else:
        assert eps < abs(x) <= A
        beam, end, top = ((PLUS, unit(5), unit(7)) if x > 0
                          else (MINUS, unit(6), unit(8)))
        bottom = mix(beam, end, (abs(x)-eps)/(A-eps))
        top = mix(INWARD, top, abs(x)/A)
    return mix(bottom, top, y/L)


def column(word, tau, eps):
    """No price or row index is available here."""
    M = A/eps
    sp = loss(eps, 0, word) + A*(1-tau)
    sm = loss(-eps, 0, word) + A*(1+tau)
    si = loss(0, L, word)
    so = loss(0, -L, word) + L
    assert sp+sm == si+so and min(sp, sm, si, so) >= 0
    a = min(sp, si)
    g = (a, sp-a, si-a, sm-si+a) + tuple(
        loss(x, y, word) + M*(abs(x)-tau*x) for x, y in EXTRA)
    assert min(g) >= 0
    assert dot(PLUS, g) == sp and dot(MINUS, g) == sm and dot(INWARD, g) == si
    return g


def free_row(x, y):
    h, v = (A+x)/L, y/L
    return ((1-h)*(1-v), h*(1-v), (1-h)*v, h*v)


def free_column(word):
    return tuple(loss(x, y, word) for y in (0, L) for x in (-A, A))


def grid(depth):
    n = 2**depth
    return [(A*i/n, L*j/n) for i in range(-n, n+1) for j in range(n+1)]


def subtract(u, v):
    return tuple(x-y for x, y in zip(u, v, strict=True))


def vector_sum(u, v):
    return tuple(x+y for x, y in zip(u, v, strict=True))


def crosscheck():
    # The word at the first left label sees exactly y, including at y=-L.
    w = (1, 0, 1, 0, 0, 0)
    assert loss(0, -L, w) == -L
    assert vector_sum(PLUS, MINUS) == vector_sum(INWARD, (0, 1, 0, 1, 0, 0, 0, 0, 0))
    # Four genuine cut columns on the ordinary corner table.
    witnesses = (w, (1, 0, 0, 0, 1, 0), (1, 0, 1, 1, 1, 0), (1, 0, 1, 0, 1, 1))
    assert [free_column(x) for x in witnesses] == [
        (0, 0, L, L), (L, L, 0, 0), (0, L, 0, L), (L, 0, L, 0)]
    history = {}
    for depth in (1, 2, 3):
        eps = A/2**(depth+1)
        M = A/eps
        tau_list = (-1, F(-2, 3), 0, F(1, 4), 1)
        columns = {(w, t): column(w, t, eps) for w in WORDS for t in tau_list}
        plain = {w: free_column(w) for w in WORDS}
        prices = grid(depth)
        assert history.keys() <= set(prices)
        rows = {p: row(*p, eps) for p in prices}
        assert eps*(M-(-M)) == L
        # Extrapolate the virtual prices from the same true anchor rows.
        for sign, beam, end in [(1, PLUS, unit(5)), (-1, MINUS, unit(6))]:
            c = (A/2-eps)/(A-eps)
            assert rows[sign*A/2, 0] == mix(beam, end, c)
            assert c <= F(1, 2)
        ties = 0
        losers = 0
        for (x, y), f in rows.items():
            assert min(f) >= 0 and max(f) <= 1
            limit = row(x, y, F(0))
            mask = tuple(value > 0 for value in f)
            assert mask == tuple(value > 0 for value in limit)
            assert max(map(abs, subtract(f, limit))) <= 2*eps/A
            assert mask == history.setdefault((x, y), mask)
            for word in WORDS:
                g = loss(x, y, word)
                assert g >= 0 and dot(free_row(x, y), plain[word]) == g
                for tau in tau_list:
                    value = dot(f, columns[word, tau])
                    assert value == g + M*(abs(x)-tau*x)
                    ties += value == 0
                    losers += g > 0 and abs(x) > tau*x
        assert ties and losers
        print("grid", depth, "rows", len(rows), "columns", len(columns),
              "M", M, "ties", ties, "losing word and translate", losers)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    crosscheck()
