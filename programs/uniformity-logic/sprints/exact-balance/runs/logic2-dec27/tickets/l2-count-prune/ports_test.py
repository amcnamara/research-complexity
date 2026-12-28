"""Check the signs read from complete connections with one unknown degree."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

src = Path(__file__).resolve().parents[5] / "bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree"
assert sha256((src/"ports.py").read_bytes()).hexdigest() == \
    "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"
sys.path.insert(0, str(src))
from ports import make

step = {4:(1,0), 5:(-1,0), 7:(0,1), 8:(0,-1)}


def negate(e):
    return (-e[0], -e[1])


def add(e, f):
    return tuple(a+b for a, b in zip(e, f))


def reduce_walk(w):
    out = []
    for x in w:
        if len(out) >= 2 and x == out[-2]:
            out.pop()
        else:
            out.append(x)
    return out


def read_segment(g, row, a, missing):
    # Only positions on this segment are used. Missing is an occurrence, even
    # when the same name also occurs elsewhere on the walk.
    known = []
    for side in (1, -1):
        pos = list(range(1, a+1)) if side == 1 else list(range(2*a, a, -1))
        if missing in pos:
            continue
        code, = [i+1 for i, j in enumerate(pos) if len(g[row[j]]) == 3]
        offset = step.get(code, (0,0))
        known.append(offset if side == 1 else negate(offset))
    assert len(set(known)) == 1
    return known[0]


def verify(a, width=3, height=2):
    n = width*height
    right = [y*width + (x+1) % width for y in range(height) for x in range(width)]
    up = [(i+width) % n for i in range(n)]
    g, blocks = make([i % (a-10) for i in range(n)], right, up, a)
    D = 2*a+1
    jumps = {}
    readings = missing_branches = 0
    all_tips = {v for _, _, group in blocks for v in group.values()}
    for i, (_, _, tips) in enumerate(blocks):
        paths = {}
        for code, tip in tips.items():
            # Follow a whole arm back to its hub using true geometry. The
            # decoder below sees only degrees along the constructed segment.
            # The extra neighbour at each tip is the matching tip.
            mate, = g[tip] & all_tips
            seq = [mate, tip]
            while len(seq) < a+2:
                prev, curr = seq[-2:]
                head, = [v for v in g[curr] if v != prev and len(g[v]) > 1]
                seq.append(head)
            paths[code] = seq[1:][::-1]
        jumps[i] = paths
    nexts = {4:right, 5:[right.index(i) for i in range(n)],
             7:up, 8:[up.index(i) for i in range(n)]}
    flip = {4:5, 5:4, 7:8, 8:7}
    arrows = {}

    def conn(i, left, j, right):
        nonlocal readings, missing_branches
        w = jumps[i][left] + jumps[j][right][::-1]
        assert len(w) == D+1
        assert all(v in g[u] for u, v in zip(w, w[1:]))
        for missing in range(D+1):
            assert read_segment(g, w, a, missing) == step.get(left, (0,0))
            readings += 1
            missing_branches += 0 < missing < D and len(g[w[missing]]) == 3
        return w

    for i in range(n):
        for code, f in nexts.items():
            j = f[i]
            inward = 3 if code in (4,5) else 6
            outward = lambda t: 2 if inward == 3 else 9 + t % (a-10)
            w = (conn(i, outward(i), i, inward)
                 + conn(i, code, j, flip[code])[1:]
                 + conn(j, inward, j, outward(j))[1:])
            assert w[0] == blocks[i][0] and w[-1] == blocks[j][0]
            arrows[i, code] = w
    rolled = zero = tested = 0
    for k in range(6):
        for word in product(step, repeat=k):
            i, delta = 0, (0,0)
            walk = [blocks[0][0]]
            for code in word:
                walk += arrows[i,code][1:]
                i, delta = nexts[code][i], add(delta, step[code])
            w = reduce_walk(walk)
            assert (len(w)-1) % D == 0
            seen = (0,0)
            for j in range(0, len(w)-1, D):
                seen = add(seen, read_segment(g, w[j:j+D+1], a, len(w)//2 - j))
            assert seen == delta
            if delta == (0,0):
                assert i == 0
                zero += 1
            elif i == 0:
                rolled += 1
            tested += 1
    assert rolled and zero and missing_branches
    print("arm, masked, branch masked, words, zero, rolled", a, readings, missing_branches, tested, zero, rolled)


if __name__ == '__main__':
    for size in (11, 12, 17):
        verify(size)
