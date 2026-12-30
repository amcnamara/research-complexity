"""Exact check of the block-order control. The selectable labels are a star."""

from itertools import combinations, permutations, product

from route import conflict, route


def scores(price, w, b, *, strict=True):
    n = len(w)
    m = n//2
    p = m*m+1
    s, rem = divmod(sum(price[i][i] for i in range(n)), m*(p+1))
    assert rem == 0
    t, rem = divmod(-m**4*s-sum(price[i][j] for i, j in combinations(range(n), 2)),
                    m*(m-1))
    assert rem == 0
    z = s+t

    def send(d, v):
        # d is twice the control in the proof.
        bias = (16*n)**4*d//2
        if strict:
            assert abs(bias) > abs(v)
        return max(0, v+bias)-max(0, bias)

    alt = send(2*(t-s), z)
    prefix = []
    for i in range(m):
        u = w[i][i]
        prefix.append(u)
        for start in range(m, n, b):
            block = range(start, min(start+b, n))
            items = []
            for j in block:
                delta = w[j][j]+w[i][j]+sum(w[j][h] for h in range(m, start))
                rank = z
                for h in block:
                    if h == j:
                        continue
                    twice = 2*(w[i][h]-w[i][j]-2*(h-j)*alt)
                    delta += send(twice, w[j][h])
                    rank += send(twice, z)
                items.append((rank, delta))
            for r in range(1, len(block)+1):
                u += sum(send(2*rank-(2*r-1)*z, delta) -
                         send(2*rank-(2*r+1)*z, delta)
                         for rank, delta in items)
                prefix.append(u)
    other = [w[i][i]+w[i][j]+w[j][j] for i in range(m) for j in range(m, n)]
    other.extend(w[i][i] for i in range(n))
    other.append(0)
    return [send(2*(s-t), u)+send(2*(t-s), v) for u, v in zip(prefix, other)] + \
        other[len(prefix):]


def test(m, b, exhaustive):
    n = 2*m
    p = m*m+1
    den = m*(p+1)*m*(m-1)
    scale = 128*den
    cases = checks = 0
    for subset in combinations(range(n), m):
        payload = sorted(set(range(n))-set(subset))
        choices = [tuple(permutations(payload[i:i+b])) for i in range(0, m, b)]
        if exhaustive:
            trials = product(*choices, repeat=m)
        else:
            trials = [tuple(c[(i+j+cases) % len(c)]
                            for i in range(m) for j, c in enumerate(choices))]
        for groups in [*trials, None]:
            if groups is None and 0 not in subset:
                continue
            if groups is None:
                w = conflict(m, subset)
                labels = [(i, j) for i in subset for j in payload]
                labels += [(i,) for i in (*subset, *payload)] + [()]
            else:
                w = [[2 for _ in range(n)] for _ in range(n)]
                for j in payload:
                    w[j][j] = 1
                labels = []
                for idx, i in enumerate(subset):
                    for j in subset:
                        w[i][j] = -2*p
                    w[i][i] = p
                    first = idx*len(choices)
                    row = sum(groups[first:first+len(choices)], ())
                    for h, j in enumerate(row, 1):
                        w[i][j] = w[j][i] = 1-2*h
                    labels.extend((i,)+row[:k] for k in range(m+1))
                labels += [(i,) for i in payload]+[()]
            a, b1 = list(combinations(range(n+1), 2))[cases % (n*(n+1)//2)]
            b1 -= 1
            # A signed perturbation of every matrix entry with l1 norm < 1/64
            # in the original coordinates. Keep both normalizations integral.
            direction = [[0]*n for _ in range(n)]
            for k, (i, j) in enumerate(combinations(range(n+1), 2)):
                j -= 1
                direction[i][j] = direction[j][i] = den*(1 if (k+cases) % 3 else -1)
            direction[a][b1] = direction[b1][a] = 2*den
            factor = scale*(n*(n+1)//2+1)
            price = [[factor*w[i][j]+direction[i][j] for j in range(n)] for i in range(n)]
            permuted, _ = route(price)
            expected = [sum(price[i][i] for i in v)+
                        sum(price[i][j] for i, j in combinations(v, 2)) for v in labels]
            actual = scores(price, permuted, b)
            assert actual == expected
            checks += len(actual)
            cases += 1
    return cases, checks


def outside(m):
    # All controls vanish here. Evaluate the same signed graph at the ties.
    w = [[0]*(2*m) for _ in range(2*m)]
    w[1][2] = w[2][1] = 1
    w[3][4] = w[4][3] = -1
    routed, _ = route(w, strict=False)
    assert all(v == 2 for row in routed for v in row)
    assert max(scores(w, routed, (2*m-1).bit_length(), strict=False)) == 8


if __name__ == "__main__":
    for size, exhaustive in ((3, True), (4, False)):
        outside(size)
        print(f"m={size}, centers and checked slot scores", test(
            size, (2*size-1).bit_length(), exhaustive))
