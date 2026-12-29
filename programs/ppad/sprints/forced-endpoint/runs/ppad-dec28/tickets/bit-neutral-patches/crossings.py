"""Check the exact seam read count and the split pair on fixed grid labels."""

from itertools import product

from patches import embed, faces, sign


def paths(n):
    # Cross from zero to n times, alternating directions.
    prefix = [(n-1, 0)]
    yield prefix.copy()
    for row in range(n):
        if row:
            prefix.append((prefix[-1][0], row))
        prefix.append((n-1+(row+1) % 2, row))
        yield prefix.copy()


def test(m, t, k, path):
    s, n = 36*m, m*k
    w, length = t*s, 6*n
    labels, (px, y) = embed(s, w, n, path)
    observed = [labels[w, length+6*j+2] for j in range(n)]
    directions = {1: 1, 0: -1, 2: 0}
    assert sum(directions[c] for c in observed) == int(path[-1][0] == n)
    if t != k or t < 3:
        return 0

    # Replace the fixed pair. Inspect every face incident to the two new labels.
    assert labels.pop((px, y)) == 0 and labels.pop((px+1, y+1)) == 1
    x = w+(t-1)*s
    assert x-1 > w+length and x+1 < 2*w
    assert all(labels.get(p, 2) == 2 for p in product(range(x-1, x+2), range(y-1, y+3)))
    labels[x, y], labels[x, y+1] = 0, 1
    added = {}
    for (i, j, f), vertices in faces(2, 3):
        word = tuple(labels.get((x-1+a, y-1+b), 2) for a, b in vertices)
        if sg := sign(word):
            added[x-1+i, y-1+j, f] = (word, sg)
    assert added == {(x-1, y, 0): ((2, 0, 1), 1), (x, y, 1): ((0, 2, 1), -1)}
    assert ((x-1-w)//s, (x-w)//s) == (t-2, t-1)
    return 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    cases = split = 0
    for m, t in [(1, 2), (1, 3), (2, 3), (1, 6), (2, 7)]:
        for k in range(1, t+1):
            for path in paths(m*k):
                cases += 1
                split += test(m, t, k, path)
    print(cases, "crossing totals,", split, "split pairs")
