"""Strict selection of price coordinates. Only the matching-star tests in paths.md."""

from itertools import combinations, product

from slots import build, label, order


def prefix(m, selectors, flags):
    payload = sorted(set(range(2*m))-set(selectors))
    p = m*m+1
    w = [[2]*(2*m) for _ in range(2*m)]
    for j in payload:
        w[j][j] = 1
    for i, a in enumerate(selectors):
        for b in selectors:
            w[a][b] = -2*p
        w[a][a] = p
        for h, j in enumerate(order(i, m, flags[i]), 1):
            w[a][payload[j]] = w[payload[j]][a] = 1-2*h
    return w


def conflict(m, selectors):
    return [[-int(i != j and ((i in selectors) == (j in selectors)))
             for i in range(2*m)] for j in range(2*m)]


def route(w, *, strict=True):
    # All inputs are integers after a common scaling. In the circuit the
    # divisions below are fixed scalar multipliers, with no rounding.
    n = len(w)
    m = n//2
    p = m*m+1
    s, rem = divmod(sum(w[i][i] for i in range(n)), m*(p+1))
    assert rem == 0
    t, rem = divmod(-m**4*s-sum(w[i][j] for i, j in combinations(range(n), 2)),
                    m*(m-1))
    assert rem == 0
    z = s+t
    tests = 0

    def send(d, v):
        # d is twice the signed control. No sign branch computes the result.
        nonlocal tests
        bias = 8*(p+1)*d
        if strict:
            assert abs(bias) > abs(v)
        tests += 2
        return max(0, v+bias)-max(0, bias)

    signs = [16*w[i][i]-8*(p+1)*s+(-2*w[0][i]-t if i else 2*t)
             for i in range(n)]

    def compact(data, side):
        length = 1 << (n-1).bit_length()
        empty = [0]*(m+n)
        nodes = []
        rank = 0
        for i, line in enumerate(data):
            d = side*signs[i]
            bits = [send(2*rank-(2*h-1)*z, z) - send(2*rank-(2*h+1)*z, z)
                    for h in range(m)]
            nodes.append([[send(d, v) for v in bits+list(line)]])
            rank += send(d, z)
        assert rank == m*z
        nodes += [[empty] for _ in range(length-n)]
        while len(nodes) > 1:
            width = 2*len(nodes[0])
            layer = []
            for j in range(0, len(nodes), 2):
                merged = []
                for residue in range(width):
                    out = empty
                    for child in nodes[j:j+2]:
                        row = child[residue % (width//2)]
                        d = 2*sum(row[h] for h in range(residue, m, width))-z
                        out = [x+send(d, v) for x, v in zip(out, row, strict=True)]
                    merged.append(out)
                layer.append(merged)
            nodes = layer
        return [row[m:] for row in nodes[0][:m]]

    def permute(data):
        return compact(data, 1) + compact(data, -1)

    rows = permute(w)
    columns = permute(list(zip(*rows, strict=True)))
    return list(map(list, zip(*columns, strict=True))), tests


def check(m):
    n = 2*m
    cases = checks = 0
    p = m*m+1
    # The second normalization reads the result of the first division.
    den = m*(p+1) * m*(m-1)
    scale = 128*den
    slots = build(m)
    for split in combinations(range(n), m):
        # Every order in the stated family for m=3, two variants for m=4.
        masks = product(range(2), repeat=m) if m == 3 else [(0,)*m, (1,)*m]
        for flags in [*masks, None]:
            part = set(split)
            if flags is None and 0 not in part:
                continue
            perm = list(split)+sorted(set(range(n))-part)
            center = conflict(m, split) if flags is None else prefix(m, split, flags)
            i, j = list(combinations(range(n+1), 2))[cases % (n*(n+1)//2)]
            j -= 1
            for delta in (0, den, -den):
                w = [[scale*z for z in row] for row in center]
                w[i][j] = w[j][i] = w[i][j]+delta
                routed, count = route(w)
                assert routed == [[w[a][b] for b in perm] for a in perm]
                checks += count
                top = []
                for row in slots:
                    top.append([u for u in row if
                                sum(center[perm[a]][perm[a]] for a in u) +
                                sum(center[perm[a]][perm[b]] for a, b in combinations(u, 2))
                                == (p if flags is not None else 0)])
                assert all(len(row) == 1 for row in top[:m*(m+1)])
                assert all(len(row) == int(flags is None) for row in top[m*(m+1):])
                if flags is not None:
                    assert {u for row in top for u in row} == {
                        label(m, 0, a, s, flags[a]) for a in range(m) for s in range(m+1)}
            cases += 1
    return cases, checks


if __name__ == "__main__":
    for size in (3, 4):
        k, count = check(size)
        print(f"m={size}: {k} centers, {3*k} routed matrices, {count} strict comparisons")
