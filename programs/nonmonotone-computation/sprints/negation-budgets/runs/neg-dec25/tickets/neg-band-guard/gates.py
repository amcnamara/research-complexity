"""Binary AND/OR replay for (11). Evaluate every word in parallel."""
from functools import cache
from math import comb


class Dag:
    def __init__(self, n):
        self.n = n
        self.mask = (1 << (1 << n))-1
        self.bits = [0, self.mask] + [
            sum(1 << z for z in range(1 << n) if z & (1 << i)) for i in range(n)]
        self.x = tuple(range(2, n+2))
        self.ops = {}

    def gate(self, both, i, j):
        if i > j:
            i, j = j, i
        if i == j:
            return i
        if i < 2:
            return i if bool(i) != both else j
        key = both, i, j
        if key not in self.ops:
            self.ops[key] = len(self.bits)
            x, y = self.bits[i], self.bits[j]
            self.bits.append(x & y if both else x | y)
        return self.ops[key]

    def meet(self, i, j):
        return self.gate(True, i, j)

    def join(self, i, j):
        return self.gate(False, i, j)

    @cache
    def ge(self, word, k):
        if k <= 0:
            return 1
        if k > len(word):
            return 0
        return self.join(self.ge(word[:-1], k),
                         self.meet(word[-1], self.ge(word[:-1], k-1)))


def compiled(n, width, t, depth, label):
    d = Dag(n)
    a, b = n//2, n//2+width-1
    assert 1 <= t <= width//2 and b <= n
    both, either, ge = d.meet, d.join, d.ge
    sites = set()

    def g(w):
        return either(ge(w,b-t+1), both(w[0], ge(w,a+t)))

    def dual(w):
        return both(ge(w,n-b+t), either(w[0], ge(w,n-a-t+1)))

    def a_gate(w):
        sites.add(w)
        return both(g(w), w[label])

    def b_gate(w):
        sites.add(w)
        return either(g(w), w[label])

    @cache
    def state(put, used):
        w = tuple(int(put) if used >> i & 1 else bit for i,bit in enumerate(d.x))
        root = a_gate(w) if put else b_gate(w)
        if used.bit_count() < depth:
            children = tuple(int(not put) if used >> i & 1
                             else state(put, used | (1 << i)) for i in range(n))
            root = (either if put else both)(root, dual(children))
        return (either if put else both)(root, ge(w, b+1 if put else a))

    def finish(use):
        a0, b0 = a_gate(d.x), b_gate(d.x)
        repaired = either(a0, both(b0, use))
        return either(ge(d.x,b+1), both(ge(d.x,a), repaired))

    # E protects z-present inputs. The other disjunct first inserts z,
    # then uses at most depth-1 further additions. D tests the top strip.
    extra = state(True,1) if depth else a_gate((1,)+d.x[1:])
    out = finish(either(state(True,0), both(extra, state(False,0))))
    expected = sum(1 << x for x in range(1 << n)
                   if x.bit_count() > b or (x.bit_count() >= a and x >> label & 1))
    misses = (expected ^ d.bits[out]).bit_count()
    assert len(d.ops) == len(d.bits)-n-2
    if depth:
        assert len(sites) == 2*sum(comb(n,j) for j in range(depth+1))-1
    return len(sites), len(d.ops), misses


if __name__ == "__main__":
    for n, width, t in [(8,3,1), (10,4,2), (12,5,2), (12,6,3)]:
        for label in (0,1):
            sites, gates, failures = compiled(n,width,t,t,label)
            assert not failures
            reduced = compiled(n,width,t,t-1,label)[-1]
            print(n, width, t, label, "sites / gates / errors / shortened errors",
                  sites, gates, failures, reduced)
            if label == 0:
                assert reduced > 0
