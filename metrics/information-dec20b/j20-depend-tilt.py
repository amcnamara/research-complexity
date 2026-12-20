"""Finite affine tilt and control tests. Exact integer log scores."""
from itertools import product
from random import Random

rng = Random(41776)
BIG = 10**60


def inv(word):
    return [(b,a) for a,b in reversed(word)]


def paths(d):
    n = 1 << d
    full = n-1
    words = {}
    for s in sorted(range(1,n), key=lambda x:(x.bit_count(),x)):
        prev = [step for t,w in words.items() if s&t == t for step in w]
        words[s] = inv(prev) + [(0,s)]
    def change(w,u):
        return sum(u[b]-u[a] for a,b in w)
    def alt(s,u):
        return sum((-1)**((s^t).bit_count())*u[t] for t in range(n) if s&t == t)
    masks = 0
    for _ in range(4):
        weights = [rng.randint(-6,6) for _ in range(n)]
        weights[full] = 0
        u = [sum(weights[j] for j in range(n) if t&j == j) for t in range(n)]
        for s,w in words.items():
            assert change(w,u) == alt(s,u) == weights[s]
            masks += 1
        def tilt(s):
            return (s*s*s + 7*s + 3)**2 + BIG*(s%17)
        for w in [words[full],inv(words[full])]:
            start = 278
            where = start
            cost = 0
            for a,b in w:
                nxt = where + u[b]-u[a]
                cost += tilt(nxt)-tilt(where)
                where = nxt
            assert where == start and cost == 0
    # A short summary can still have full alternating displacement.
    bad = [int(t==full) for t in range(n)]
    assert change(words[full],bad) == 1
    print("d",d,"tested displacements",masks,"steps in full move",len(words[full]))


def actual_odds():
    d = 4
    n = 1 << d
    def score(s):
        return BIG*(s**3-11*s)
    def letter(t):
        return sum((j-2)*((t>>j)&1) for j in range(d))
    def summary(x):
        return sum(map(letter,x))
    def parity(x):
        return sum(int(t==n-1) for t in x)
    def polynomial(x):
        return score(summary(x))+parity(x)
    turns = 0
    for x in product(range(n),repeat=3):
        for i in range(3):
            t = x[i]
            for b in range(n):
                y = x[:i]+(b,)+x[i+1:]
                r = summary(x) - letter(t) + letter(b)
                assert summary(y)==r
                true = polynomial(y)-polynomial(x)-score(r)+score(summary(x))
                assert true == parity(y)-parity(x)
                if abs(polynomial(y)-polynomial(x))>=BIG:
                    turns += 1
    print("huge cancellations",turns,"out of",n**4*3)
    assert turns>100000


if __name__=="__main__":
    for d in [4,5,6]:
        paths(d)
    actual_odds()
