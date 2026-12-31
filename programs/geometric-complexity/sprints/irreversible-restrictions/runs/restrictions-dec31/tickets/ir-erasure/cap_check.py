"""Finite exact checks of the all-price identity and the counts on register patches."""

from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


class Register:
    def __init__(self, u, p):
        self.u, self.p = u, p
        self.ell = (2*u).bit_length()
        self.n = 3*u
        assert 1 <= p <= u and self.ell <= u
        self.labels = range(self.n)
        self.keys = [(i,) for i in self.labels] + list(combinations(self.labels, 2))
        self.D = len(self.keys)
        self.X, self.Y = range(u), range(u, 2*u)
        self.U = range(2*u, 2*u+self.ell)
        self.anchor = tuple((u >> (i-2*u)) & 1 if i in self.U else 0 for i in self.labels)
        self.H = 12*u+(4*u+2)*(2**p-1)
        self.products = u*u+u*(u-1)//2

    def score(self, w, word):
        return sum(w[key] for key in self.keys if all(word[i] for i in key))

    def raw(self, a, z):
        # Direct polynomial expansion using only bit squares and pair products.
        h = list(a)+[0]*self.u+[-2**i for i in range(self.ell)]
        h += [0]*(self.n-len(h))
        t = [0]*self.u+list(z)+[0]*self.u
        w = {(i,): -2*self.u*x-x*x+self.u*t[i]+x*t[i] for i, x in enumerate(h)}
        for i, j in combinations(self.labels, 2):
            w[i, j] = -2*h[i]*h[j] + h[i]*t[j] + h[j]*t[i]
        return w

    def run(self, w):
        self.log = []
        group = "H"

        def hinge(x):
            self.log.append((group, x))
            return max(x, 0)

        def absolute(x):
            return 2*hinge(x)-x

        def minimum(x, y):
            return x-hinge(x-y)

        def clip(x, y):
            return hinge(x+y)-hinge(x-y)-y

        def build(s, a, z, theta):
            ans = dict.fromkeys(self.keys, 0)
            for i in self.X:
                ans[i,] = -2*self.u*a[i]-s
                for j in self.Y:
                    ans[i, j] = absolute(theta*(a[i]+z[j-self.u]))-s
            for i, j in combinations(self.X, 2):
                ans[i, j] = -2*(absolute(theta*(a[i]+a[j]))-s)
            for j in self.Y:
                ans[j,] = self.u*z[j-self.u]
            for k in self.U:
                b = 1 << (k-2*self.u)
                ans[k,] = b*(2*self.u-b)*s
                for i in self.X:
                    ans[i, k] = 2*b*a[i]
                for j in self.Y:
                    ans[j, k] = -b*z[j-self.u]
                for l in self.U:
                    if k < l:
                        ans[k, l] = -2*b*(1 << (l-2*self.u))*s
            return ans

        A = [w[i, 2*self.u]*Q(1, 2) for i in self.X]
        Z = [-w[j, 2*self.u] for j in self.Y]
        s = absolute(A[0])
        for x in A[1:]:
            s = minimum(s, absolute(x))
        a = [clip(x, s) for x in A]
        t, z, loss = s, [], []
        for x in Z:
            z.append(clip(x, t))
            loss.append(absolute(z[-1]))
            t -= loss[-1]

        def branch(b, width, values):
            nonlocal group
            if len(b) == self.p:
                group = b
                ans = build(width, values[:self.u], values[self.u:], b[-1])
                group = "H"
                return ans
            plus = hinge(minimum(A[len(b)], width))
            v = [clip(x, plus) for x in values]
            left = branch(b+(1,), plus, v)
            right = branch(b+(-1,), width-plus, [x-y for x, y in zip(values, v)])
            return {k: left[k]+right[k] for k in self.keys}

        v = branch((), s, a+z)
        signs = tuple(1 if x >= 0 else -1 for x in A)
        assert v == build_without_hinges(self, signs, s, z)
        group = "residual"
        r = {k: w[k]-v[k] for k in self.keys}
        total = sum(r.values())
        bound = 2*sum(absolute(x+total) for x in r.values())
        assert bound >= sum(abs(x) for x in r.values())
        group = "H"
        s2 = minimum(t, bound)+sum(minimum(x, bound) for x in loss)
        z2 = [clip(x, bound) for x in z]
        a2 = [clip(x, s2) for x in a]
        group = "capped"
        v2 = build(s2, a2, z2, 1)
        assert v2 == build_without_hinges(self, signs, s2, z2)
        assert sum(g == "H" for g, x in self.log) == self.H
        assert len(self.log) == self.H+(2**self.p+1)*self.products+self.D
        return {k: r[k]+v2[k] for k in self.keys}, bound


def build_without_hinges(reg, a, s, z):
    if s == 0:
        assert not any(z)
        return dict.fromkeys(reg.keys, 0)
    return {k: s*x for k, x in reg.raw(a, [Q(y, s) for y in z]).items()}


def off_patch():
    rand = Random(982344)
    reg = Register(3, 2)
    changed = 0
    trials = 0
    for scale in (0, 1, 20, 2000):
        for _ in range(10):
            a = [rand.choice((-1, 1)) for _ in reg.X]
            z = [Q(rand.randint(-4, 4), 12) for _ in reg.X]
            base = reg.raw(a, z)
            w = {k: scale*x+Q(rand.randint(-4, 4), 5) for k, x in base.items()}
            w2, b = reg.run(w)
            changed += int(w != w2)
            for word in product((0, 1), repeat=reg.n):
                g = reg.score(w, word)-reg.score(w, reg.anchor)
                g2 = reg.score(w2, word)-reg.score(w2, reg.anchor)
                assert max(0, g) == max(0, g2)
                trials += 1
    assert 0 < changed < 40
    print("off patch: prices changed, word checks", changed, trials)


def on_patch():
    reg = Register(4, 3)
    appearances = {}
    counts = set()
    for a in product((-1, 1), repeat=reg.u):
        baseline = None
        for z in product((Q(-1, 8), 0, Q(1, 8)), repeat=reg.u):
            w2, b = reg.run(reg.raw(a, z))
            assert b == 0 and not any(w2.values())
            strict = 0
            for i, (g, val) in enumerate(reg.log):
                if g != "H" and val:
                    assert g == a[:reg.p]
                    appearances.setdefault(i, set()).add(a)
                    strict += 1
            assert strict == reg.u**2 + sum(x == y for x, y in combinations(a, 2))
            counts.add(strict)
            if baseline is None:
                baseline = [g for g, _ in reg.log]
            assert baseline == [g for g, _ in reg.log]
    assert max(map(len, appearances.values())) == 2**(reg.u-reg.p)
    print("on patch: H, excess, outside strict counts", reg.H, len(reg.log), sorted(counts))


if __name__ == "__main__":
    off_patch()
    on_patch()
