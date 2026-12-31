"""Three announced affine images, simultaneous loss of unchanged columns."""
from itertools import combinations, product

K = 6
B = 4
N = K + B
PAIRS = tuple(combinations(range(K + 1), 2))
AMBIENT = tuple(combinations(range(N + 1), 2))
MASKS = tuple(product((0, 1), repeat=2))
CASES = ((1, 1, 1, 1, 1, 1), (1, 3, 1, 2, 1, 3), (3, 2, 1, 1, 4, 3))
WORDS = tuple(product((0, 1), repeat=K))


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def sign_word(x):
    return (1,) + tuple(1 - 2 * y for y in x)


def complete(x, weights):
    m = dot(x, weights)
    assert 0 <= m < 1 << B
    return sign_word(x + tuple((m >> j) & 1 for j in range(B)))


def menu(weights):
    # The exposure is a squared linear equation in signed variables.
    u = (sum(weights) - (1 << B) + 1,) + tuple(-w for w in weights) + tuple(1 << i for i in range(B))
    w = tuple(2 * u[i] * u[j] for i, j in AMBIENT)
    words = [complete(x, weights) for x in WORDS]
    assert all(dot(z, u) == 0 for z in words)
    # A signed axis lifted by averaging with its character, scaled by 2^K.
    columns = []
    for i, j in PAIRS:
        col = tuple(sum(z[i]*z[j]*z[a]*z[b] for z in words) for a, b in AMBIENT)
        assert dot(col, w) == 0
        assert all(c == (1 << K) * int((a, b) == (i, j))
                   for c, (a, b) in zip(col, AMBIENT) if b <= K)
        for s in (4, -4, 8 * K, -8 * K):
            columns.append(tuple(s * v for v in col))
    return w, columns


def score(mask, payload):
    def value(x):
        l = mask[0]*x[0] + mask[1]*x[1] - x[4] - 2*x[5]
        return l*l if payload is None else l*(l+1)//2 - l*x[payload]
    words = [(sign_word(x), value(x)) for x in WORDS]
    return tuple(sum(z[i]*z[j]*val for z, val in words) if j <= K else 0
                 for i, j in AMBIENT)


def ranks(rows):
    # A larger cost receives a smaller rank.
    order = sorted(range(len(rows[0])), key=lambda i: tuple(row[i] for row in rows),
                   reverse=True)
    ranks = [0] * len(order)
    for i, slot in enumerate(order):
        ranks[slot] = i + 1
    return ranks


def replay(merged):
    faces = [menu(w) for w in CASES]
    prices = {mask: [score(mask, step) for step in (2, 3, None)] for mask in MASKS}
    terms = [cols for _, cols in faces]
    if merged:
        terms = [list(dict.fromkeys(col for cols in terms for col in cols))]
    indices = list(product(range(len(faces)), MASKS))
    end, start = {}, {}
    big = 1 + 2 * max(abs(dot(block[0], col)) for block in prices.values()
                      for cols in terms for col in cols)
    for j, mask in indices:
        end[j, mask] = []
        start[j, mask] = []
        for cols in terms:
            rows = [tuple(dot(price, col) for col in cols)
                    for price in [faces[j][0], *prices[mask]]]
            # Use the same large integer on all factors and branches.
            cost = [big * a + b for a, b in zip(rows[0], rows[1])]
            assert dot(cost, ranks(rows)) == dot(cost, ranks([cost]))
            start[j, mask].append(cost)
            end[j, mask].append(ranks(rows))
    tests = [(i, j) for i, j in product(indices, repeat=2) if i[0] == j[0] and i != j]
    for i, j in tests:
        for _, f in tests:
            # Keep f's chosen permutations at all prices.
            losses = [dot(w, v) - dot(w, ranks([w])) for w, v in zip(start[i], end[f])]
            assert min(losses) >= 0
            if j == f:
                assert losses[0 if merged else i[0]] >= (1 << (2 * K))
    return len(faces) * len(PAIRS), len(tests), len(tests)**2


if __name__ == "__main__":
    print("Separate permutations, axes, comparisons and crosses", replay(False))
    print("Combined permutation, axes, comparisons and crosses", replay(True))
