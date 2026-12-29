"""Logical replay of receiver.md on genuine and counterfactual prefixes."""
from itertools import product
from random import Random

rng = Random(19)


def fold(pairs, tail):
    for x, y in reversed(pairs):
        tail = (x and y) or ((x or y) and tail)
    return int(tail)


class Code:
    def __init__(self, k, b, starts, extra=False):
        self.k, self.b, self.q, self.h = k, b, 2**b, k + int(extra)
        n = 2**k
        self.n = n
        if extra:
            assert not b
            starts = set(range(n))
        starts.update(range(0, n, self.q))
        room = n if extra else n - len(starts)
        assert room > 0
        self.maxrank = 7 * room // 16
        self.d = max(b, ((16 * k * n - 1) // room).bit_length())
        self.seg = {}
        self.s = [0] * n
        self.code = [0] * n
        prev = -1
        for x in reversed(range(n)):
            if x in starts:
                self.seg[x] = (x, n - 1)
                n = x
        for x in range(self.n):
            if x in starts:
                prev += 1
                start = x
            self.s[x] = start
            self.code[x] = prev + sum((x >> i) * (1 << (i-self.d))
                                      for i in range(self.d, k))
            if x:
                assert (self.code[x] > self.code[x-1]) == (x in starts)
        width = (1 << self.h) - (room + 1) // 2
        assert self.code[-1] + self.maxrank <= width
        self.passes = []
        for j in range(self.h):
            bits = min(k, j + self.d)
            err = (2 << (k - bits)) - 1 if bits < k else 0
            after = width // 2 + err
            assert after < width and (after << (j + 1)) < 2**self.h
            self.passes.append((bits, width - after))
            width = after
        assert width == 0

    def history(self, x, r, length):
        low = hist = 0
        for a, inc in self.passes[:length]:
            shift = self.k - a
            yes = self.code[x >> shift << shift] + r >= low + inc
            low += yes * inc
            hist = hist * 2 + yes
        return hist, low

    def trial(self, p, r, pivot, old):
        k = self.k
        digs = [p >> (k - i - 1) & 1 for i in range(k)]
        # Monotone cut producers sharing even the first NOT. Every producer
        # returns the specified bit on true supplies. Other calls need not.
        def producer(i, supplies):
            want = digs[i] if i < k else old
            return int(all(s or digs[j] for j, s in enumerate(supplies))) if want else int(
                any(s and digs[j] for j, s in enumerate(supplies)))
        def lower_last(w, i):
            return ((w * 2 + 1) << (k-i-1)) - 1
        permanent = []
        h = low = w = 0
        for j in range(self.h + 1):
            through = max(0, j - self.d - 1) if j < self.h else k - self.b
            while len(permanent) < through:
                i = len(permanent)
                last = lower_last(w, i)
                bit = producer(i, permanent)
                supply = int(self.history(last, r, j)[0] >= h)
                assert bit + supply == 1 and bit == digs[i]
                permanent.append(supply)
                w = 2 * w + bit
            if j == self.h:
                break
            a, inc = self.passes[j]
            def phi(x):
                return int(self.history(x, r, j + 1)[0] >= 2*h + 1)
            pairs, tentative, u = [], [], 0
            for i in range(a):
                bit = producer(i, permanent[:i] + tentative[len(permanent):])
                supply = phi(lower_last(u, i))
                pairs.append((bit, supply))
                tentative.append(supply)
                u = u * 2 + bit
                if bit == supply:
                    break  # later flags are immaterial to the outer fold
            ans = fold(pairs, phi(u << (k-a)) if len(pairs) == a else 1)
            h = h * 2 + ans
            low += inc * ans
            assert (h, low) == self.history(p, r, j + 1)
        assert low == self.code[p] + r and w == p >> self.b
        L, tags = [], []
        for y in range(self.q):
            sup, pairs = permanent.copy(), []
            for i in range(k - self.b, k):
                bit = producer(i, sup)
                sup.append(1 - (y >> (k - i - 1) & 1))
                pairs.append((bit, sup[-1]))
            L.append(fold(pairs, 0))
            tags.append(fold(pairs, producer(k, sup)))
            assert L[-1] == (p % self.q > y)
            assert tags[-1] == (2 * (p % self.q) + old >= 2 * y + 1)
        flags = []
        for start in range(w*self.q, (w+1)*self.q):
            if start not in self.seg:
                continue
            a, c = self.seg[start]
            if (a % self.q == 0 or L[a % self.q - 1]) and self.history(c, r, self.h)[0] >= h:
                flags.append(start)
        assert flags == [self.s[p]]
        assert low - self.code[flags[0]] == r
        if pivot is not None:
            assert tags[pivot % self.q] == old


def run():
    counts = [0, 0, 0]
    for k in (1, 2, 3):
        n = 2**k
        for b in range(1, k + 1):
            cuts = [x for x in range(n) if x % (2**b)]
            for mask in range((1 << len(cuts)) - 1):
                code = Code(k, b, {x for i, x in enumerate(cuts) if mask >> i & 1})
                for p in range(n):
                    a, c = code.seg[code.s[p]]
                    for r, old, y in product(range(code.maxrank+1), (0, 1), [None, *range(a,c+1)]):
                        if y is not None and y != p and (p > y) != old:
                            continue
                        code.trial(p, r, y, old)
                        counts[int(y is None)] += 1
    for k in (4, 11, 14):
        for b in (0, 1, 3, 4):
            code = Code(k, b, {i for i in range(2**k) if rng.randrange(4) == 0}, b == 0)
            for _ in range(100):
                p = rng.randrange(2**k)
                r = rng.choice([0, code.maxrank, rng.randrange(code.maxrank + 1)])
                a, c = code.seg[code.s[p]]
                y = rng.randint(a, c)
                code.trial(p, r, y, int(p > y) if p != y else rng.randrange(2))
                counts[2] += 1
    return counts


if __name__ == "__main__":
    print("required, omitted, larger/shared", run())
