"""Replay row replies, the quota decomposition, full face vectors and degree."""
from bisect import bisect
from itertools import product
from math import comb
import sys
from pairs import parent, sha256, colour, inspect, fixed

for f, digest in [
        ("gaps.py", "554409a4858705c42b1f8de0cbc0316afb474015dc1d73e7a42b55ef12bc6849"),
        ("compact.py", "148727403909eef6d66d279921512e7f6b6a8ea83ff4a11681831ef9de2ab703")]:
    assert sha256((parent / f).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
from gaps import costs, response, width
from compact import allocate, orders
sys.path.pop(0)


def quota(s, d):
    p, q = costs(s, d)
    assert p+q <= 2 and abs(d) <= s
    assert (d+s-p) % 3 == 0
    return (d+s-p)//3, (s-q-d)//3


def phase(a, b):
    return (int(b > a), a+b) if a*b else (int(a == 0), 0)


class Game:
    def __init__(self, H, t):
        self.H, self.W, self.t = H, H//2, t
        self.known = {0: 0, H: 0}
        self.sites = [0, H]
        self.guard = (0, H)
        self.A = H//3
        self.state = {}
        self.mark = None
        self.reads = []
        self.special = 0
        self.core = 0
        self.fixed = {7+3*i+j: j for i in range(t//2) for j in (0, 1)}

    def split(self, y):
        if y in self.known:
            return
        k = bisect(self.sites, y)
        l, r = self.sites[k-1:k+1]
        u, v = self.known[l], self.known[r]
        i, j = y-l, r-y
        a, b = quota(i+j, v-u)
        loss = a+b - width(i-1) - width(j-1)
        if self.guard == (l, r):
            near, far = (u, v) if i <= j else (v, u)
            s, h = min(i, j), max(i, j)
            for d in (0, 1, -1):
                if (sum(costs(s, d)) <= 2 and sum(costs(h, far-near-d)) <= 2):
                    break
            z = near + d
            self.guard = (y, r) if i <= j else (l, y)
            x, w = self.guard
            t = self.H - (w-x)
            slack = t - abs(z) - abs(far)
            assert slack >= (t+1)//3
            self.core += 1
            if t >= 36:
                assert slack >= 12 and max(abs(z), abs(far)) <= 36
                self.guard = None
            child = [quota(i, z-u), quota(j, v-z)]
            for start, quotas in zip((l, y), child):
                self.state[start] = phase(*quotas)
        else:
            sig, M = self.state.pop(l)
            if self.A <= 1:
                sig = int(b > 0)
                self.special += int(a*b != 0 and loss)
            x, drop = response(i, j, v-u, sig)
            assert drop == loss
            if loss and self.A == 1 and not b:
                assert a == 1 and i == j == 1 and self.mark is None
                self.mark = (y, u, v)
            small, large = (l, y) if i <= j else (y, l)
            w1, w2 = sorted((width(i-1), width(j-1)))
            if a*b and self.A > 1:
                F, G = (a, b) if sig == 0 else (b, a)
                left, right, _ = allocate(F, G, w1, w2, loss)
                smallQ, bigQ = [p[sig] for p in (left, right)]
            else:
                smallQ = min(w1, a - loss*(not sig))
                bigQ = a - loss*(not sig) - smallQ
            for key, A, w in ((small, smallQ, w1), (large, bigQ, w2)):
                self.state[key] = (sig, M) if 0 < A < w and 2*w > M else phase(A, w-A)
            raw = -i + costs(i, x)[0] + 3*(smallQ if small == l else bigQ)
            z = u + raw
            child = [quota(i, z-u), quota(j, v-z)]
        change = a-sum(e[0] for e in child)
        assert min(change, loss-change) >= 0
        self.A -= change
        self.known[y] = z
        self.sites.insert(k, y)
        assert abs(z) <= self.W-6
        if self.mark:
            assert self.A == 0

    def read(self, x, y):
        self.split(y)
        z = self.known[y]
        if x == 0:
            c = int(y <= 3)
        elif x == 3 and y in self.fixed:
            c = self.fixed[y]
        elif x == self.W and self.mark and y == self.mark[0]:
            _, l, r = self.mark
            c = (2+l if r-l == 2 else 2-l-r) % 3
        else:
            radius = max(0, self.W-5-abs(x-self.W))
            c = (2 + min(max(z, -radius), radius)) % 3
        self.reads.append((x, y, c))
        return c

    def fill(self):
        z = [0]
        switches = []
        for l, r in zip(self.sites, self.sites[1:]):
            d = self.known[r]-self.known[l]
            a, b = quota(r-l, d)
            k, rem = divmod(r-l, 3)
            used = min(a, 2*k)
            up, mix = divmod(used, 2)
            dn = k-up-mix
            if self.guard == (l, r):
                common = min(up, dn)
                stages = [1, -1]*common + [1]*(up-common) + [-1]*(dn-common)
            else:
                stages = [1]*up + [-1]*dn
            for direction in stages + [0]*mix:
                base = len(z)-1
                s, t = direction or 1, direction or -1
                h = z[-1]
                z += [h+s, h+3*direction-t, h+3*direction]
                switches += [(base+1, (2+h-s) % 3, base, 1, s),
                             (base+2, (2+h+t) % 3, base+2, 0, t)]
            tail = self.known[r]-z[-1]
            if rem == 1:
                z.append(z[-1]+tail)
            elif rem == 2:
                sign = 1 if tail > 0 else -1
                middle = sign if abs(tail) == 2 else 0
                other = 0 if middle else -sign
                switches.append((r-1, (2+z[-1]+other) % 3, r-1, 0, sign))
                z += [z[-1]+middle, z[-1]+tail]
            assert len(z) == r+1 and z[-1] == self.known[r]
        assert sum(s > 0 for *_, s in switches) == self.A
        assert max(map(abs, z)) <= self.W-6
        assert all(abs(v-w) <= 1 for v, w in zip(z, z[1:]))
        assert all(z[y] == h for y, h in self.known.items())
        assert all(y not in self.known for y, *_ in switches)
        assert self.core <= 36
        return z, switches

    def finish(self, n, U):
        H, W = self.H, self.W
        z, choices = self.fill()
        total = len(choices)
        assert total >= width(U)
        b = min((2*n-1-self.t)//2-1, width(U))
        assert b > 0 and (self.mark is not None or self.A > 0)
        choices.sort(key=lambda x: x[-1] > 0, reverse=True)
        free = choices[:b]
        always = []
        if self.mark:
            y, l, r = self.mark
            assert r-l in (1, 2)
            kind = int(r-l == 1 and l != z[y])
            new = (2+l if r-l == 2 else 2-l-r) % 3
            always = [(y, new, y-kind, kind, 1)]
        threshold = 1+sum(s < 0 for *_, s in free)-len(always)
        assert 1 <= threshold <= b
        cols = self.make_grid(z)
        sampled = sum(1 << y for y in self.known)
        transcript = None
        coeff = 0
        for bits in product((0, 1), repeat=b):
            expected = set(fixed(self.t))
            test = cols.copy()
            test[W] = cols[W].copy()
            active = always + [c for c, bit in zip(free, bits) if bit == (c[-1] > 0)]
            for y, new, edge, kind, s in active:
                test[W][(2+z[y]) % 3] &= ~(1 << y)
                test[W][new] |= 1 << y
                expected.update(((W-1, edge, kind, -s), (W, edge, kind, s)))
            assert all(colour(test, x, y) == c for x, y, c in self.reads)
            # Other columns are immutable. Check every bit of all
            # observed seam rows, including off-seam requests.
            visible = tuple(c & sampled for c in test[W])
            if transcript is None:
                transcript = visible
            assert visible == transcript
            seen = inspect(test)
            assert seen == expected and sum(s > 0 for *_, s in seen) <= n
            D = sum(s for x, y, k, s in seen if x >= W)
            assert D == sum(bits)+1-threshold
            coeff += (-1)**(b-sum(bits))*(D > 0)
        assert coeff == (-1)**(b-threshold) * comb(b-1, threshold-1)
        return 2**b, 2**b*2*H*H, int(bool(always)), self.special, int(b==width(U))

    def make_grid(self, z):
        H, W = self.H, self.W
        all_rows = (1 << (H+1))-1
        below = [0]*(W+1)
        above = [0]*(W+1)
        common = [0]*3
        for y, v in enumerate(z):
            (above if v > 0 else below)[abs(v)] |= 1 << y
            common[(2+v) % 3] |= 1 << y
        neg = pos = 0
        cols = [None]*(H+1)
        for x in range(W, -1, -1):
            r = max(0, x-5)
            neg |= below[r+1]
            pos |= above[r+1]
            col = [v & ~(pos | neg) for v in common]
            col[(2-r) % 3] |= neg
            col[(2+r) % 3] |= pos
            assert (col[0] | col[1] | col[2]) == all_rows
            cols[x] = cols[H-x] = col
        cols[0] = [all_rows ^ 15, 15, 0]
        low = sum(1 << y for y, c in self.fixed.items() if c == 0)
        cols[3] = [low, 2*low, all_rows ^ (3*low)]
        return cols


def replay(n, t, U, order):
    g = Game(1152*n, t)
    seed = sum(x+y+k+s for x, y, k, s in fixed(t)[:t])+1
    sites = list(range(1, g.H)) if order is None else order
    for k in range(g.H-1-U):
        y = sites.pop(seed % len(sites)) if order is None else sites[k]
        x = (g.W, g.W-1, g.W+1, 2, 3, g.H-1, seed % g.H)[seed % 7]
        seed = (31*seed + x+y+g.read(x, y)) % (g.H+1)
        if k % 127 == 0:
            # Audit the same returned row twice without changing the game.
            c = g.read(g.W, y)
            assert g.read(g.W, y) == c
    return g.finish(n, U)


def all_pieces(limit=25):
    # Test the complete block assembly independently of the read order.
    # A single active switch must contribute exactly the predicted pair.
    # Any two on adjacent sites exercise all joint cases of a triangle.
    cases = tests = 0
    for s in range(2, limit+1):
        for d in range(-s, s+1):
            if sum(costs(s, d)) > 2:
                continue
            a, b = quota(s, d)
            for start in (0, 1, 2):
                g = Game(1152, 0)
                g.sites, g.known = [0, s], {0: 0, s: d}
                g.A, g.guard = a, None
                z, choices = g.fill()
                assert len(choices) == a+b
                assert len(set(y for y, *_ in choices)) == len(choices)
                cases += 1
                base = [(h+2+start) % 3 for h in z]
                words = [()] + [(c,) for c in choices]
                words += [(u, v) for u, v in zip(choices, choices[1:]) if u[0]+1 == v[0]]
                for subs in words:
                    word = base.copy()
                    wanted = {}
                    for y, val, edge, kind, sign in subs:
                        word[y] = (val+start) % 3
                        wanted[edge, kind] = -sign
                        wanted[edge, kind+2] = sign
                    got = {}
                    for e, (x, y, p, q) in enumerate(zip(base, base[1:], word, word[1:])):
                        for k, triple in enumerate(((x, p, y), (q, y, p), (p, x, q), (y, q, x))):
                            if len(set(triple)) == 3:
                                got[e, k] = 1 if (triple[1]-triple[0]) % 3 == 1 else -1
                    assert got == wanted
                    tests += 1
    return cases, tests


if __name__ == "__main__":
    print("maximal gap words, local tests", *all_pieces(), flush=True)
    runs = [replay(n, t, U, order)
            for n, t, counts in ((3, 0, [1, 2, 350, 3455]), (5, 1, [2, 3, 4, 5]))
            for U in counts for order in orders(1152*n)]
    print("transcripts, grids, triangles, fixed activations, special losses, exact transition",
          len(runs), *map(sum, zip(*runs)))
