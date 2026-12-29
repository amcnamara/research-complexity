"""One mobile positive even after almost every seam position is read."""
from pairs import colour, inspect, positive
from route import Prefix, lane


class Adversary:
    def __init__(self, n, t):
        p = Prefix(n, t + t % 2)
        self.H, self.W = p.H, p.W
        self.cols = p.cols
        self.fixed = p.supplied
        self.supplied = sorted(p.supplied)[:t]
        self.a, self.curr = 9, 1
        self.b = None
        self.q = (p.W-24)//25
        self.rows = {s: {y for y in range(1, p.H) if positive(y) == s}
                     for s in (False, True)}
        self.outside, self.offcols, self.reads = set(), set(), []
        self.bends = self.skips = 0
        zero = sum(6 << y for y in range(0, p.H, 4))
        self.base = [zero, 0, p.all ^ zero]
        self.word = [(0, 1, 1, 0)[y % 4] for y in range(p.H+1)]
        self.move(1, 1, [lane(2, y) for y in range(p.H+1)], self.profile(1))
        self.cols[10:p.H-5] = [self.base]*(p.H-15)

    def profile(self, i=None, j=None):
        out = self.word.copy()
        for pos, val, diff in ((i, -1, -3), (j, 2, 3)):
            if pos is not None:
                out[pos] += val - self.word[pos]
                for y in range(pos+1, self.H+1):
                    out[y] += diff
        assert max(map(abs, out)) <= 4
        assert all(abs(a-b) <= 1 for a, b in zip(out, out[1:]))
        return out

    def move(self, x, step, old, new):
        for z in range(9):
            col = [0]*3
            for y, (a, b) in enumerate(zip(old, new)):
                height = min(max(a, min(b, z-4)), max(b, 4-z))
                col[(2+height) % 3] |= 1 << y
            if z == 0 and self.bends:
                assert self.cols[x] == col
            self.cols[x+step*z] = col
        self.bends += 1

    def extend(self, start, end, step):
        assert step*(end-start) >= 0
        col = self.cols[start]
        for x in range(start+step, end+step, step):
            self.cols[x] = col

    def guard(self, new):
        left = self.b is None
        x, step = (self.a, 1) if left else (self.b, -1)
        while any(x+step*z in self.offcols for z in range(1, 9)):
            self.extend(x, x+8*step, step)
            x += 8*step
            self.skips += 1
        if left:
            u, v = self.profile(self.curr), self.profile(new)
            self.a = x+8
            assert self.a < self.W
        else:
            u, v = self.profile(self.i, self.curr), self.profile(self.i, new)
            self.b = x-8
            assert self.b > self.W
        self.move(x, step, u, v)
        self.curr = new

    def turn(self, i):
        self.guard(i)
        self.i = i
        end = self.H-6
        while any(end-z in self.offcols for z in range(9)):
            end -= 9
            self.skips += 1
        self.curr = min(self.rows[False])
        self.b = end-8
        assert self.b > self.W
        self.extend(self.a, self.b-1, 1)
        self.move(end, -1, self.word, self.profile(i, self.curr))

    def read(self, x, y):
        s = positive(y)
        left = self.b is None
        if left and s and self.rows[True] == {y}:
            self.turn(y)
        elif (y == self.curr and
              (self.a < x < self.W if left else self.W < x < self.b)):
            alt = next(v for v in range(1, self.H)
                       if positive(v) == left and v not in self.outside and v != y)
            self.guard(alt)
        self.rows[s].discard(y)
        if x != self.W:
            self.outside.add(y)
            self.offcols.add(x)
        c = colour(self.cols, x, y)
        self.reads.append((x, y, c))
        return c

    def finish(self):
        left = self.b is None
        assert len(self.reads) <= self.H-2
        assert sum(x != self.W for x, y, c in self.reads) <= self.q
        self.guard(min(self.rows[left]))
        for right in (False, True):
            X = self.W-1+int(right)
            cols = self.cols.copy()
            if left:
                cols[self.a:X+1] = [self.cols[self.a]]*(X-self.a+1)
            else:
                cols[X+1:self.b] = [self.cols[self.b]]*(self.b-X-1)
            assert all(colour(cols, x, y) == c for x, y, c in self.reads)
            faces = inspect(cols)
            assert set(self.supplied) <= self.fixed <= faces
            (x, y, k, s), = faces - self.fixed
            assert (x, y, s) == (X, self.curr//2*2, 1)
            assert sum(s for x, y, k, s in faces if x >= self.W) == int(right)
        return 1, int(not left), self.bends, self.skips, 4*self.H*self.H


def run(n, t, mode):
    tree = Adversary(n, t)
    W, H, q = tree.W, tree.H, tree.q
    if mode == "before":
        for _ in range(q):
            tree.read(tree.a+1, tree.curr)
    elif mode == "blocked":
        for k in range(q//2):
            tree.read(10+8*k, 0)
            tree.read(H-6-9*k, H)
    elif mode == "far":
        for h in range(q):
            tree.read(W-1, tree.curr)
    elif mode == "witness":
        for x, y, k, s in tree.supplied:
            tree.read(x, y)
    elif mode == "row":
        # The last positive request may even be outside the central strip.
        for h in sorted(tree.rows[True])[1:]:
            tree.read(W, h)
        tree.read(0, 1)
    if mode == "after":
        for h in sorted(tree.rows[True]):
            tree.read(W, h)
        for _ in range(q):
            tree.read(tree.b-1, tree.curr)
    if mode == "mixed":
        for _ in range(q//2):
            tree.read(tree.a+1, tree.curr)
        for h in sorted(tree.rows[True]):
            tree.read(W, h)
        for _ in range(q-q//2):
            tree.read(tree.b-1, tree.curr)
    order = (False, True) if mode in ("before", "witness") else (True, False)
    for sign in order:
        for h in sorted(tree.rows[sign]):
            if len(tree.reads) < H-2:
                tree.read(W, h)
    assert len(tree.reads) == H-2
    return tree.finish()


if __name__ == "__main__":
    tests = [run(n, t, mode) for n, t in ((1, 0), (2, 1), (2, 2), (3, 4))
             for mode in ("before", "after", "mixed", "far", "blocked",
                          "row", "witness", "plain")]
    print("transcripts, turns, connectors, skipped blocks, triangles",
          *map(sum, zip(*tests)))
