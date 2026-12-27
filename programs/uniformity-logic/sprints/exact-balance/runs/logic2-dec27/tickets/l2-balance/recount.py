"""Exercise the pinned one-isolate voter on uncoloured graphs and test the counts."""
from hashlib import sha256
from itertools import combinations_with_replacement
from pathlib import Path
import sys

source = (Path(__file__).resolve().parents[5] / "bounded-invariance" / "runs" /
          "logic-dec27" / "tickets" / "logic-clock-squares")
for name, digest in [
    ("pointed.py", "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"),
    ("replay.py", "41a1921e6d76802a5478d8f53781a438df3962a733fdaba9a7423a1792ed392a"),
]:
    assert sha256((source / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from replay import catalogue, graph, positions, size, union, voters


def path(r):
    assert r != 1
    return [{i-1, i+1} & set(range(r)) for i in range(r)]


def graphs():
    letters, local = catalogue((1, 2, 3))
    alphabet = list(dict.fromkeys(x for xs in letters.values() for x in xs))
    c = size(10+len(alphabet))
    parts = {w: graph(xs, *positions(w), alphabet, 1, 0, 303+w)
             for w, xs in letters.items()}

    def sample(widths, j, r, expected_e, join=False):
        a = len(widths)
        area = sum(w*w for w in widths)
        if join:
            assert widths == (2, 2)
            h, v = positions(2)
            h += [u+4 for u in h]
            v += [u+4 for u in v]
            for i in (1, 3):
                h[i], h[i+4] = h[i+4], h[i]
            pieces = [graph(2*letters[2], h, v, alphabet, 1, 0, 483)]
        else:
            pieces = [parts[w] for w in widths]
        g = union([g0 for g0, _ in pieces] + [path(r), [set() for _ in range(j)]])
        offset, expected = 0, set()
        for part, tail in pieces:
            expected.update(offset + f for f in tail)
            offset += len(part)
        if j == 1:
            expected.add(len(g)-1)
        assert len(g) == 2*c*area - a + j + r
        assert all(x not in row and len(row) <= 3 and all(x in g[y] for y in row)
                   for x, row in enumerate(g))
        actual = voters(g, alphabet, local, 1)
        assert actual == expected
        assert 2*(len(actual)+expected_e) == len(g)
        return len(g)

    # Same size as a single side-three square, exact and inexact outcomes.
    total = sample((3,), 1, 0, 0)
    assert sample((1, 2, 2), 1, 2, 2) == total
    total *= 2
    tests = 2
    # Both branches of the deficit law, an actual join across cuts, and shifts.
    for seq, j, r, e, joined in [
        ((2, 2), 2, 0, 2, True),
        ((2, 2), 2, 0, 2, False),
        ((1, 1, 1), 1, 2, 2, False),
        ((1, 1, 1), 3, 0, 3, False),
        ((1, 1, 1, 2), 1, 3, 3, False),
        ((1, 1, 1, 2), 2, 2, 4, False),
        ((1, 1, 1), 1, 0, 1, False),
        ((1,), 1, 2, 1, False),
        ((1,), 1, 6, 3, False),
        ((2,), 1, 2*(c//2), c//2, False),
    ]:
        total += sample(seq, j, r, e, joined)
        tests += 1
    print("c, graphs, marks", c, tests, total)


def sums(squares, count, limit):
    return {sum(xs) for xs in combinations_with_replacement(squares, count)
            if sum(xs) <= limit}


def counts():
    # Generate all small *clean* systems by cells and leftovers, then regroup
    # by n and e, without using the aligned or shifted formula in generation.
    tests = 0
    for c in (5, 8, 11):
        cap = c-2
        limit = 40
        for squares in ((1, 4, 9), (4, 9, 16), (1,), ()):
            layers = {a: sums(squares, a, limit+1) for a in range(1, 2*cap+2)}
            possible = set()
            for a, areas in layers.items():
                for j in range(1, 2*cap+2):
                    for r in range(2*cap+2):
                        if r == 1:
                            continue
                        for area in areas:
                            n = 2*c*area-a+j+r
                            b = c*area-a+int(j == 1)
                            if n % 2 == 0 and n//2-b <= cap:
                                possible.add((n, n//2-b))
            for k in range(1, limit+1):
                nominal = 2*c*k
                for e in range(cap+1):
                    expected = ((e == 0 and k in squares) or
                                (e >= 2 and k in layers[e] | layers[e+1]))
                    assert ((nominal, e) in possible) == expected
                    tests += 1
                    if 2*e < c:
                        losses = {x for x in range(e+1) if (nominal+2*e, x) in possible}
                        assert losses == ({e} if k in squares else set())
                        tests += 1
    print("aligned and shifted checks", tests)


if __name__ == "__main__":
    counts()
    graphs()
