"""Finite controls on first occurrences, lifted cell corners and votes."""
from itertools import product
from random import Random


def rank(z, pins):
    return sum(((z >> i) & 1) << j for j, i in enumerate(pins))


def first_ge(a, pins, target, n):
    """Minimum z >= a realizing a prescribed rank, if there is one."""
    mask = sum(1 << i for i in pins)
    val = sum(((target >> j) & 1) << i for j, i in enumerate(pins))
    if a & mask == val:
        return a
    for k in range(n):  # highest position of disagreement
        if a >> k & 1:
            continue
        z = ((a >> k) + 1) << k | (val & ((1 << k)-1))
        if z & mask == val:
            return z
    return None


def compress(a, b, pins):
    """Return compact vertex ranks and physical step representatives."""
    split = (a ^ b).bit_length()-1
    c = (b >> split << split)-1
    p = lambda z: rank(z, pins)
    x = list(range(p(a), p(c)+1))
    y = list(range(p(c+1), p(b)+1))
    left = [first_ge(a, pins, r, b.bit_length())-1 for r in x[1:]]
    right = [first_ge(c+1, pins, r, b.bit_length())-1 for r in y[1:]]
    return x+y, left+[c]+right


def intervals():
    runs = edges = 0
    for n in range(1, 6):
        for mask in range(1 << n):
            pins = [i for i in range(n) if mask >> i & 1]
            seq = [rank(x, pins) for x in range(1 << n)]
            for a in range(1 << n):
                for b in range(a+1, 1 << n):
                    q, pick = compress(a, b, pins)
                    assert (q[0], q[-1]) == (seq[a], seq[b])
                    assert 1 <= len(pick) < 2 << len(pins)
                    assert len(pick)+1 == len(q)
                    assert pick == sorted(set(pick))
                    assert a <= pick[0] <= pick[-1] < b
                    c = (b >> ((a ^ b).bit_length()-1) << ((a ^ b).bit_length()-1))-1
                    assert c in pick
                    for t, u, v in zip(pick, q, q[1:]):
                        assert seq[t:t+2] == [u, v]
                        if t != c:
                            assert v == u+1
                            assert max(seq[a if t < c else c+1:t+1]) == u
                    runs += 1
                    edges += len(pick)
    print("intervals and lifted steps", runs, edges)


def axis(cuts, pins):
    verts = [rank(0, pins)]
    reps = []
    idx = {0: 0}
    for a, b in zip(cuts, cuts[1:]):
        vs, rs = compress(a, b, pins)
        assert verts[-1] == vs[0]
        verts.extend(vs[1:])
        reps.extend(rs)
        idx[b] = len(reps)
    return verts, reps, idx


def sign(a, b, c):
    return 0 if len({a, b, c}) < 3 else 1 if (b-a) % 3 == 1 else -1


def grids():
    seed = Random(731)
    totals = [0]*5
    for w in (72, 144, 180):
        for trial in range(24):
            def sample(n):
                size = (0, 1, n, seed.randrange(n+1))[trial % 4]
                return sorted(seed.sample(range(n), size))

            px, py = sample((2*w).bit_length()), sample(w.bit_length())
            xs, xx, cx = axis([0, 1, w-2, w-1, w, w+1, 2*w-1, 2*w], px)
            ys, yy, cy = axis([0, 1, w-1, w], py)
            table = [[seed.randrange(3) for _ in range(1 << len(py))]
                     for _ in range(1 << len(px))]

            def colour(i, j, a, b, width, height, seam):
                if j == 0 and i in (seam-1, seam):
                    return int(i == seam)
                if i in (0, width) or j in (0, height):
                    return 2
                return table[a][b]

            raw_x = [rank(x, px) for x in range(2*w+1)]
            raw_y = [rank(y, py) for y in range(w+1)]
            assert cx[w] == cx[w-1]+1 and cy[1] == 1
            small = [[colour(i, j, a, b, len(xx), len(yy), cx[w])
                      for j, b in enumerate(ys)] for i, a in enumerate(xs)]
            signed = 0
            for i, j in product(range(len(xx)), range(len(yy))):
                x, y = xx[i], yy[j]
                assert (i >= cx[w]) == (x >= w)
                corners = []
                for dx, dy in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    v = colour(x+dx, y+dy, raw_x[x+dx], raw_y[y+dy], 2*w, w, w)
                    assert v == small[i+dx][j+dy]
                    corners.append(v)
                a, b, c, d = corners
                for s in (sign(a, b, c), sign(a, c, d)):
                    signed += s
                    if s:
                        vote = (x >= w) ^ (s < 0)
                        totals[3+int(vote)] += 1
                totals[1] += 1
            assert signed == 1
            totals[0] += 1
            totals[2] += 2*w*w
    print("grids, compact cells, original cells, votes zero and one", *totals)


if __name__ == "__main__":
    intervals()
    grids()
