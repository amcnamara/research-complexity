"""Exact small minimax control, and gap adversary for the height construction."""
from bisect import bisect
from functools import cache
from itertools import product
from random import Random


def costs(length, diff):
    return (length+diff) % 3, (length-diff) % 3


def width(u):
    return (2*u+2)//3


def increment(a, b):
    return (b-a+1) % 3-1


def minimax(H):
    # Use only complete word values and the ternary decision recurrence.
    @cache
    def solve(word):
        choices = [j for j, c in enumerate(word) if c < 0]
        if not choices:
            total = sum(increment(a, b) for a, b in zip(word, word[1:]))
            assert total % 3 == 0
            D = -total//3
            return D, D, (0,)
        best = [H]*len(choices)
        for j in choices:
            replies = [solve(word[:j]+(c,)+word[j+1:]) for c in range(3)]
            lo = min(row[0] for row in replies)
            hi = max(row[1] for row in replies)
            for i, child_scores in enumerate(zip(*(row[2] for row in replies))):
                best[i] = min(best[i], max(child_scores))
        return lo, hi, (hi-lo if lo <= 0 < hi else 0, *best)
    scores = solve((2,)+(-1,)*(H-1)+(2,))[2]
    assert scores == tuple(width(u) for u in reversed(range(H)))
    return scores


def response(a, b, c, charge):
    p, q = costs(a+b, c)
    assert p+q <= 2
    loss = int(a % 3 != 0 and b % 3 != 0 and (a % 3, b % 3) != (2, 2))
    for x in range(3):
        f, g = costs(a, x), costs(b, c-x)
        if sum(f) > 2 or sum(g) > 2:
            continue
        if all(f[j]+g[j] == old + 3*loss*(j == charge) for j, old in enumerate((p, q))):
            assert not loss or min(f[charge], g[charge]) >= 1
            return x, loss
    raise AssertionError((a, b, c, charge))


class Transcript:
    def __init__(self, L):
        self.L, self.H = L, 9*L
        self.sites, self.colours = [0, self.H], {0: 2, self.H: 2}
        self.left = [3*L, 3*L]  # A and B
        self.losses = [0, 0]   # grouped by requested height

    def read(self, y):
        if y in self.colours:
            return self.colours[y]
        k = bisect(self.sites, y)
        i, j = self.sites[k-1:k+1]
        side = int(2*y > self.H)
        charge = (self.losses[side] % 2 if sum(self.losses) < self.L
                  else int(self.left[0] <= self.left[1]))
        x, loss = response(y-i, j-y, self.colours[j]-self.colours[i], charge)
        self.colours[y] = (self.colours[i]+x) % 3
        self.sites.insert(k, y)
        self.left[charge] -= loss
        self.losses[side] += loss
        return self.colours[y]

    def lift(self, D):
        assert -self.left[1] <= D <= self.left[0]
        intervals = []
        for i, j in zip(self.sites, self.sites[1:]):
            a, b = self.colours[i], self.colours[j]
            p, q = costs(j-i, b-a)
            assert p+q <= 2
            intervals.append((j-i, i-j+p, increment(a, b), j-i-q))
        assert sum(x[1] for x in intervals) == -3*self.left[0]
        assert sum(x[3] for x in intervals) == 3*self.left[1]
        delta = -3*D - sum(x[2] for x in intervals)
        z = [0]
        for length, lo, center, hi in intervals:
            change = min(max(delta, lo-center), hi-center)
            assert change % 3 == 0
            delta -= change
            val = center+change
            for j in range(length):
                z.append(z[-1] + (1 if val > 0 else -1)*(j < abs(val)))
        assert not delta and z[-1] == -3*D
        assert all((z[y]+2) % 3 == c for y, c in self.colours.items())
        return z


def check():
    for H in (3, 6, 9):
        print(H, minimax(H))
    for a, b, c, charge in product(range(1, 4), range(1, 4), range(3), range(2)):
        if sum(costs(a+b, c)) <= 2:
            response(a, b, c, charge)
    rng = Random(77104)
    count = 0
    for n in (1, 2, 5):
        L = 128*n
        H = 9*L
        sites = list(range(1, H))
        for order in range(6):
            if order == 1:
                sites.reverse()
            elif order == 2:
                sites.sort(key=lambda x: abs(2*x-H))
            elif order == 3:
                sites.sort(key=lambda x: (x % 3, x))
            elif order > 3:
                rng.shuffle(sites)
            word = Transcript(L)
            for r in range(H):
                u = H-1-r
                b = min(2*n-1, width(u))
                A, B = word.left
                assert A+B >= width(u) and A >= (b+1)//2 and B >= b//2
                if u < 8 or r in (0, L//2, 2*L, H//2):
                    for D in range(-(b//2), (b+1)//2+1):
                        z = word.lift(D)
                        assert max(map(abs, z)) <= H//2-L//8+3*n
                        count += 1
                if u:
                    word.read(sites[r])
    print(count, "compatible walks with height control")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
