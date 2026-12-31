"""Test (13) and the mask selection on a partial data space with uneven costs."""
from itertools import product

M, J, P = 4, 32, 384
rows = range(M)
signs = list(product((-1, 1), repeat=M))
walsh = [tuple((-1)**((i & k).bit_count()) for k in rows) for i in rows]


def forward(x, shift, mask):
    return tuple(mask[i]*x[(i-shift) % M] for i in rows)


def transpose(x, shift, mask):
    return tuple(x[(i+shift) % M]*mask[(i+shift) % M] for i in rows)


def test_balance():
    # Sum of conjugates on every matrix unit. No diagonality assumption on X.
    for i, j, k, l in product(rows, repeat=4):
        total = sum(mask[i]*mask[j]*((i-shift) % M == k)*((j-shift) % M == l)
                    for shift, mask in product(rows, walsh))
        assert total == M*(i == j)*(k == l)
    print("16 signed row permutations, all 256 conjugation coefficients")


# E consists of the 4x1 constant columns. At the all-positive query distribute
# the coefficient over 16 identical labels. Cost is zero on balanced queries.
def charge(x):
    if sum(x) == 0:
        return 0
    return 16 if sum(x) == M else 1


def test_lists():
    assert P == 3*M*J
    blocks = [(shift, mask, (4*r+shift) % J)
              for r, shift, mask in product(range(24), rows, walsh)]
    assert len(blocks) == P
    costs = {}
    mean = P*sum(map(charge, signs))//len(signs)
    for x, outer in product(signs, repeat=2):
        word = tuple(a*b for a, b in zip(x, outer))
        costs[x, outer] = sum(charge(transpose(word, t, v)) for t, v, _ in blocks)
    for x in signs:
        assert sum(costs[x, outer] for outer in signs) == len(signs)*mean
    assert max(costs.values()) > 2*mean
    masks = (signs[0], signs[1])
    worst = 0
    for x in signs:
        outer = min(masks, key=lambda sigma: costs[x, sigma])
        paid = set()
        W = [[0]*M for _ in range(J)]
        for label, (t, v, e) in enumerate(blocks):
            word = tuple(a*b for a, b in zip(x, outer))
            inner = transpose(word, t, v)
            n = charge(inner)
            if not n:
                continue
            # Each lift coefficient is <D_outer P_l 1, U_:e>/12.
            # Three complete Walsh bases per output, each with squared norm 4.
            column = forward((1,)*M, t, v)
            for offset in range(n):
                paid.add((outer, label, offset))
                for i in rows:
                    W[e][i] += (16//n)*sum(inner)*outer[i]*column[i]
        assert len(paid) == costs[x, outer] <= 2*mean
        worst = max(worst, len(paid))
        # Each output is supported on its own column before output mixing.
        assert all(W[e][i] == 12*16*x[i] for e in range(J) for i in rows)
    print("all 16 queries, 128 units, 32 outputs,",
          "mean, unmasked maximum and two-mask maximum", mean, max(costs.values()), worst)


def test_partial():
    # Every coordinate functional of the answer has disjoint input support.
    # The number of nonzero supports is its exact real rank.
    for m in (2, 4, 6, 8, 10, 12):
        j = m*m
        d = m+j-1
        good = 0
        rank_sum = 0
        for x in product((-1, 1), repeat=m):
            coeff = x+(sum(x),)*(j-1)
            rank = int(any(coeff[:m])) + sum(v != 0 for v in coeff[m:])
            rank_sum += rank
            if sum(x) == 0:
                good += 1
                paid = set(range(m))
                assert rank == 1
                assert all(k in paid or v == 0 for k, v in enumerate(coeff))
            else:
                assert rank == j and len(coeff) == d
        assert good*(m+1) >= 2**m >= 2*good
        assert 2*rank_sum >= j*2**m
    print("partial coverage, balanced words and exact ranks on 5460 sign inputs")


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    test_balance()
    test_lists()
    test_partial()
