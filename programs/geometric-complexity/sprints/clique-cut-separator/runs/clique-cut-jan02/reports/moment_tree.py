"""Exact moment tests for changes to a Hamming payment on two sign lists."""

from itertools import product


def char(z, a):
    return 1 - 2 * (bin(z & a).count("1") % 2)


def edges(n, d):
    for a in range(1, 1 << n):
        if bin(a).count("1") <= d:
            yield a, a & (a - 1), a & -a


def bad(n, d):
    # Uniform parity classes have equal moments through degree 2d < n.
    X, Y = [[z for z in range(1 << n) if char(z, -1) == b] for b in (-1, 1)]
    tree = list(edges(n, d))
    F = [0] + [a for a, _, _ in tree]
    size = len(X)
    count = negative = 0
    for I, J in [(X, Y), (Y, X)]:
        for x in I:
            # Multiply the signed joint weights by size squared.
            L = [sum(char(x ^ y, a) for a in F) for y in J]
            assert sum(L) == size
            negative += sum(v < 0 for v in L)
            for a, p, i in tree:
                assert sum(t * char(y, p) for t, y in zip(L, J) if (x ^ y) & i) == 0
                count += 1
    assert negative > 0
    return count


def good(n, d):
    # The full character now splits at degree d. Use every tree edge
    # also in smaller terms, leaving a strict gap.
    tree = list(edges(n, d))
    k = len(tree)
    terms = [((1 << d) - 1, (1 << n) - (1 << d), k + 1)]
    terms += [(a, tree[j - 1][0], (-1)**j) for j, (a, _, _) in enumerate(tree)]
    # For even n, the half of the full set and its complement fit.
    assert all(a in {t[0] for t in tree} for a, b, _ in terms)
    assert all(b in {t[0] for t in tree} for a, b, _ in terms)
    words = range(1 << n)
    score = {x: sum(w * char(x, a ^ b) for a, b, w in terms) for x in words}
    X, Y = [[z for z in words if char(z, -1) == b] for b in (-1, 1)]
    lo, hi = max(score[x] for x in X), min(score[y] for y in Y)
    assert lo < hi
    # Aggregate arbitrary coefficients by the edge carrying the prefix.
    def coefficients(z, side):
        out = {a: 0 for a, _, _ in tree}
        for a, b, w in terms:
            node, far = (a, b) if side == 'column' else (b, a)
            while node:
                i = node & -node
                out[node] += 2*w * char(z, far ^ i)
                far ^= i
                node ^= i
        return out

    row = {x: coefficients(x, 'row') for x in X}
    col = {y: coefficients(y, 'column') for y in Y}
    t = 2 * sum(abs(w) for _, _, w in terms)
    scale = 2*t*k + 1
    for x, y in product(X, Y):
        payment = 0
        remaining = {1 << j: scale for j in range(n)}
        for a, p, i in tree:
            remaining[i] -= 2*t
            if (x ^ y) & i:
                # The column sign equals the negative of the row sign.
                for u, s in [(row[x][a], char(y, p)), (-col[y][a], char(x, p))]:
                    assert t >= abs(u)
                    payment += (t+u)*((1+s)//2) + (t-u)*((1-s)//2)
        assert min(remaining.values()) > 0
        payment += sum(c for i, c in remaining.items() if (x ^ y) & i)
        payment += lo-score[x] + score[y]-hi
        assert payment == scale * bin(x ^ y).count("1") - (hi-lo)
    return len(X) * len(Y)


if __name__ == "__main__":
    print("Conditional cancellations", sum(bad(n, d) for n in range(3, 8)
                                            for d in range(1, (n+1)//2)))
    print("Repaired comparisons", sum(good(n, (n+1)//2) for n in range(2, 8)))
