"""Bit-level replay for advice.md. All indexes are zero based. Standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def layout(n, p, spread=False):
    """First m rows of a cyclic shift, r private bits apiece, d hint bits for a."""
    t = 1 << n
    m = t if spread else (t + 2) // 3
    r = min(n, p // m)
    d = (n + r + 1) // 2
    width = 1 << (d - r)
    q = width + int(r < n - 1)
    assert m*r <= p and r <= d <= n
    assert n-d <= d-r and width == 1 << ((n-r+1)//2)
    return m, r, d, width, q


class Protocol:
    """The object stores only public parameters. Neither reader method takes advice."""

    def __init__(self, n, p, spread=False):
        self.n = n
        self.h = self.t = 1 << n
        self.p = p
        self.m, self.r, self.d, self.width, self.q = layout(n, p, spread)
        self.low = n - self.d
        self.short = 1 << self.low
        self.prefix_mask = (1 << self.r) - 1

    def advise(self, x, start, a):
        """Pack the private prefixes before the row and table are available."""
        b = (a + 1) % 4
        return sum((x[(start+j) % self.t][b] >> (self.n-self.r)) << (self.r*j)
                   for j in range(self.m))

    def prefix(self, advice, slot):
        return (advice >> (slot * self.r)) & self.prefix_mask

    def hint(self, u, z, start, a):
        if (u-start) % self.t >= self.m:
            return z[a]
        b = (a+1) % 4
        first = z[a] >> self.low
        second = (z[b] >> (self.d-self.r)) & (self.short-1)
        return (first << self.low) | second

    def reply(self, advice, u, v, hint, start, a, coin):
        half = self.h // 2
        left = (v & ((1 << half)-1)).bit_count() % 2
        right = (v >> half).bit_count() % 2
        c = 2*left + right
        slot = (u-start) % self.t
        if slot >= self.m:
            return (v >> hint) & 1 if c == a else coin

        b = (a+1) % 4
        mask = (1 << self.width)-1
        if c == b:
            block = (self.prefix(advice, slot) << self.low) | (hint & (self.short-1))
            data = (v >> (block*self.width)) & mask
            if self.r >= self.n-1:
                return data
            return (1 << self.width) | data
        if c == a:
            first = hint >> self.low
            data = (v >> (first*self.short)) & ((1 << self.short)-1)
            if self.r >= self.n-1:
                assert self.short == 1
                return mask * data
            return data
        return mask * coin

    def read(self, u, z, reply, start, a):
        if (u-start) % self.t >= self.m:
            return reply & 1
        if self.r >= self.n-1 or reply >> self.width:
            offset = z[(a+1) % 4] % self.width
        else:
            offset = z[a] % self.short
        return (reply >> offset) & 1


def target(v, z, h):
    # Compute the two parities independently of the code inside reply().
    half = h//2
    label = 0
    for start in (0, half):
        label = 2*label + sum((v >> i) & 1 for i in range(start, start+half)) % 2
    return (v >> z[label]) & 1


def check_packing(code):
    """Every possible column of four addresses for each choice of b."""
    h = code.h
    assert h == 4
    for column in product(range(h), repeat=h):
        x = [tuple((v+i) % h for i in range(4)) for v in column]
        for start, a in product(range(h), range(4)):
            advice = code.advise(x, start, a)
            assert 0 <= advice < 1 << code.p
            for slot in range(code.m):
                expected = x[(start+slot) % h][(a+1) % 4] >> (code.n-code.r)
                assert code.prefix(advice, slot) == expected


def check_coins(code, u, x, tables):
    """Use every possible public row shift, position shift and fallback for each input."""
    z = x[u]
    messages = []
    for start, a in product(range(code.t), range(4)):
        advice = code.advise(x, start, a)
        hint = code.hint(u, z, start, a)
        assert 0 <= advice < 1 << code.p and 0 <= hint < 1 << code.n
        messages.append((start, a, advice, hint))
    count = 0
    for v in tables:
        answer = target(v, z, code.h)
        wins = 0
        for start, a, advice, hint in messages:
            for coin in (0, 1):
                w = code.reply(advice, u, v, hint, start, a, coin)
                assert 0 <= w < 1 << code.q
                wins += code.read(u, z, w, start, a) == answer
        assert wins == 5*code.t + code.m and wins*3 >= 16*code.t
        count += 1
    return count


def small():
    # Only the selected slot is ever read. Pack all possible columns separately above.
    for spread in (False, True):
        for p in range(9):
            code = Protocol(2, p, spread)
            check_packing(code)
            count = 0
            for u in range(4):
                x = [tuple((i+j) % 4 for j in range(4)) for i in range(4)]
                for z in product(range(4), repeat=4):
                    x[u] = z
                    count += check_coins(code, u, x, range(16))
            print("h=4", "uniform" if spread else "selected", "p", p, "q", code.q,
                  "success", Fraction(20 + code.m, 32), "local cases", count)


def larger():
    rng = Random(53297)
    count = 0
    for n in (3, 4, 5, 7):
        h = 1 << n
        m = (h+2)//3
        for p in sorted({r*m for r in range(n+1)} | {n*h//3, n*h}):
            code = Protocol(n, p)
            x = [tuple(rng.randrange(h) for _ in range(4)) for _ in range(h)]
            for u in (0, h-1):
                for z in ((h-1,)*4, (0, h//2, 1, h-1), x[u]):
                    x[u] = z
                    v = rng.getrandbits(h)
                    # Flip each half independently to realize all four labels.
                    tables = [v ^ i ^ (j << (h//2)) for i,j in product(range(2), repeat=2)]
                    count += check_coins(code, u, x, tables)
    print("larger cases", count)


def joint():
    """A single advice bit chosen by comparing two scores on the whole array."""
    h = t = 8
    # In each selector fiber, seeing one table bit leaves any other bit fair.
    for c in range(4):
        tables = [v for v in range(256)
                  if 2*((v & 15).bit_count() % 2) + ((v >> 4).bit_count() % 2) == c]
        assert len(tables) == 64
        for i, j in product(range(h), repeat=2):
            pairs = Counter(((v >> i) & 1, (v >> j) & 1) for v in tables)
            if i != j:
                assert len(pairs) == 4 and set(pairs.values()) == {16}

    # The hint is z[0]. For selector zero the reply uses this address.
    # Otherwise advice a selects the address (z[0]+a) mod h.
    def scores(z):
        return tuple(sum(i == (z[0]+a) % h for i in z[1:]) for a in (0, 1))

    def advice(x):
        totals = [sum(v) for v in zip(*(scores(z) for z in x))]
        return int(totals[1] > totals[0])

    first, second, neutral = (0,0,0,0), (0,1,1,1), (0,2,2,2)
    tail = [neutral]*(t-2)
    assert advice([first, second]+tail) == advice([second, first]+tail) == 0
    assert advice([second, second]+tail) == 1
    # The deterministic rule can fail on a fixed input despite a good mean.
    assert advice([neutral]*t) == 0 and target(4, neutral, h) == 1 and (4 & 1) == 0

    row = Counter(scores(z) for z in product(range(h), repeat=4))
    hist = Counter({(0,0): 1})
    for _ in range(t):
        nxt = Counter()
        for (i,j), weight in hist.items():
            for (a,b), freq in row.items():
                nxt[i+a,j+b] += weight*freq
        hist = nxt
    count = h**(4*t)
    assert sum(hist.values()) == count
    means = []
    for fn in (lambda i,j: i, lambda i,j: j, max):
        means.append(Fraction(sum(h**fn(i,j)*w for (i,j), w in hist.items()), count))
    assert means[0] == means[1] == Fraction(15,8)**(3*t)
    assert means[0] < means[2] < means[0] + means[1] <= 2*256**t
    extra = Fraction(sum(max(i,j)*w for (i,j), w in hist.items()), count*t)
    success = Fraction(1,2) + (1+extra)/8
    assert success > Fraction(2,3)
    print("joint advice arrays", count, "average success", success,
          "selected moment / fixed moment", means[2]/means[0])


def rounding():
    count = 0
    for n in list(range(2, 33)) + [63, 64, 127, 128, 255, 256]:
        t = 1 << n
        m = (t+2)//3
        edges = {j*m for j in range(n+1)} | {n*t//3, n*t}
        for p in sorted({a+i for a in edges for i in (-1, 0, 1) if a+i >= 0}):
            _, r, _, _, q = layout(n, p)
            assert (n-r)*t <= max(0, n*t-3*p) + 2*t
            if p >= n*t//3:
                assert q <= 2
            if p >= n*m:
                assert q == 1
            count += 1
    print("integer layout cases", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use normal Python with assertions enabled.")
    small()
    larger()
    joint()
    rounding()
