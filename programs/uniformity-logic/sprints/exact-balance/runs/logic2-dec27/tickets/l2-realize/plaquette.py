"""Switch two distant horizontal tips. Only a geometric two-letter fixture."""
import sys
from hashlib import sha256
from pathlib import Path
from typing import NamedTuple

from glue import ball, distances, edge, drop

tickets = Path(__file__).resolve().parents[5] / "bounded-invariance/runs/logic-dec27/tickets"
for file, digest in [
    ("logic-clock-squares/pointed.py", "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"),
    ("logic-symmetry-degree/ports.py", "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"),
]:
    path = tickets / file
    assert sha256(path.read_bytes()).hexdigest() == digest
    sys.path.insert(0, str(path.parent))
from ports import make, size
from pointed import voters


class Letter(NamedTuple):
    x: bool
    y: bool


def side(g, u, v, r):
    p = ball(g, u, r, (u, v))
    assert sum(map(len, p.values())) == 2 * (len(p)-1)

    def typ(x, parent):
        return tuple(sorted(typ(y, x) for y in p[x] if y != parent))

    return typ(u, None)


def trial(w):
    letters = [Letter(False, False), Letter(True, True)]
    k = 10 + len(letters)
    c, length = size(k), 2*k + 1
    threshold = 6 * length
    r = threshold - 1
    h = [i//w*w + (i+1) % w for i in range(w*w)]
    v = [(i+w) % (w*w) for i in range(w*w)]
    g, pieces = make([1] + [0]*(w*w-1), h, v, k, seed=901)
    # Turn the last corner tail position into the isolate.
    tip = pieces[0][1][-1]
    drop(g, tip, next(iter(g[tip])))
    assert len(g) == 2*c*w*w
    a, b = 3*w+3, 9*w+9
    x, y = pieces[a][2][4], pieces[h[a]][2][5]
    u, z = pieces[b][2][4], pieces[h[b]][2][5]
    for p in x, y:
        assert {u, z}.isdisjoint(distances(g, p, 2*r+1))
    assert side(g, x, y, r-1) == side(g, u, z, r-1)
    assert side(g, y, x, r-1) == side(g, z, u, r-1)
    root = pieces[a][0]
    old = ball(g, root, r)
    assert sum(map(len, old.values())) == 2*(len(old)-1)
    old = ball(g, root, threshold)
    assert sum(map(len, old.values())) >= 2*len(old)
    # The historical reader checks commutation before calling this rule.
    def scores():
        return len(voters(g, letters, lambda *_: None, 1))

    before = scores()
    assert 2*before == len(g)
    print("Side, vertices, radius, original votes", w, len(g), threshold, before)
    drop(g, x, y)
    drop(g, u, z)
    edge(g, x, z)
    edge(g, u, y)
    h[a], h[b] = h[b], h[a]
    broken = [i for i in range(w*w) if v[h[i]] != h[v[i]]]
    after = scores()
    assert 0 not in broken and len(broken) == 4 and before - after == 4*c
    print("Broken squares and new votes", broken, after)


if __name__ == "__main__":
    trial(13)
