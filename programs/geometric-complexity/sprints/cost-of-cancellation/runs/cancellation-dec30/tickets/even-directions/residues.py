"""Exact rank certificate for the two 17-dimensional matrix algebras."""

H, p = 17, 101
idx = range(H)


def shift(k, sign=1, flipped=()):
    return [[(sign if j not in flipped else -sign) % p if (j+k) % H == i else 0
             for j in idx] for i in idx]


def plus(a, b, c=1):
    return [[(x+c*y) % p for x, y in zip(u, v)] for u, v in zip(a, b)]


def mul(a, b):
    cols = tuple(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) % p for col in cols] for row in a]


def solve(a, b):
    mat = [x+y for x, y in zip(a, b)]
    for i in idx:
        j = next(j for j in range(i, H) if mat[j][i])
        mat[i], mat[j] = mat[j], mat[i]
        inv = pow(mat[i][i], -1, p)
        mat[i] = [inv*x % p for x in mat[i]]
        for k in idx:
            if k != i:
                t = mat[k][i]
                mat[k] = [(x-t*y) % p for x, y in zip(mat[k], mat[i])]
    ans = [row[H:] for row in mat]
    assert mul(a, ans) == b
    return ans


def certify(gens):
    pivots = {}
    frontier = []

    def insert(mat):
        row = sum(mat, [])
        for i in range(H**2):
            if row[i]:
                if i not in pivots:
                    inv = pow(row[i], -1, p)
                    pivots[i] = [x*inv % p for x in row]
                    frontier.append(mat)
                    return
                t = row[i]
                row = [(x-t*y) % p for x, y in zip(row, pivots[i])]

    insert(shift(0))
    sizes = [len(pivots)]
    while frontier and len(pivots) < H**2:
        old, frontier = frontier, []
        for x in old:
            for g in gens:
                insert(mul(g, x))
                if len(pivots) == H**2:
                    return sizes+[len(pivots)]
        sizes.append(len(pivots))
    return sizes


def check():
    identity, cycle = shift(0), shift(1)
    C, D = [], []
    for j in range(2, 8):
        v = shift(j, 1 if j < 5 else -1, (0, j))
        a, b = plus(identity, v, -1), plus(cycle, v)
        if j < 5:
            C.append(solve(b, a))
        else:
            D.append(solve(a, b))
    for g, h in ((D, C), (C, D)):
        dims = certify([mul(x, y) for x in g for y in h])
        print(dims)
        assert dims[-1] == H**2


if __name__ == "__main__":
    check()
