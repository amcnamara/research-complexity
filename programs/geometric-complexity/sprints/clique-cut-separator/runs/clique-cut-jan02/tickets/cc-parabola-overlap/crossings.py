"""Exact finite controls for the overlapping complementary matching pairs."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod

from pairings import g


def shift(b):
    seen = {}
    for i in range(b+1):
        r = (1 << i) % b
        if r in seen:
            return i, seen[r]
        seen[r] = i
    raise AssertionError("pigeonhole")


def edge(i, j):
    return (i, j) if i < j else (j, i)


def counts(masks):
    d = Counter()
    for mask, w in masks:
        for e in combinations(mask, 2):
            d[e] += w
    return d


def all_pairs(s):
    k = 3*s
    four = range(0, 4*k, 4)
    fixed = [(4*k, 4*k+1), (4*k+2, 4*k+3)]

    def match(xs):
        return sorted(fixed + [
            e for a, x in zip(four, xs) for e in
            ([(a, a+1), (a+2, a+3)] if x else [(a, a+3), (a+1, a+2)])])

    union = None
    for x in product((0, 1), repeat=k-1):
        c = Counter(match([0, *x]))
        c.update(match([1, *(1-i for i in x)]))
        if union is None:
            union = c
        assert c == union
    assert len(union) == 4*k+2
    print("pairings of equal aggregate", 2**(k-1))


def expose(q, p, n):
    return q*q*g(n)+(2*q-1)*((n-1)*p-(n-2)*n)+(p-n)**2-p-n


def div_test(shifts):
    odd = [a-b for a, b in shifts]
    offsets = [(sum(js), (-1)**len(js)) for j in range(1, len(odd)+1)
               for js in combinations(odd, j)]
    H = prod((1 << i)-1 for i in odd)

    def decode(v):
        carry = 0
        y = []
        for i in range(12):
            prior = carry+sum(sign*y[i-u] for u, sign in offsets if u <= i)
            out = (v >> i) & 1
            y.append((out-prior) % 2)
            carry = (prior+y[-1]-out)//2
            assert abs(carry) <= 17
        val = sum(a << i for i, a in enumerate(y))
        return val if val*H == v else None

    for v in range(4096):
        assert decode(v*H) == v
        assert decode(v*H+1) is None
    assert decode(4096*H) is None
    print("odd division checks", 8193)


def padded(s, data, E):
    k = 3*s
    M = E*sum(data.values())//comb(s, 2)
    b = [E*sum(v for ij, v in data.items() if i in ij)//(s-1) for i in range(k)]
    b += [M, M]
    z = {(i, j): E*data[i, j] if j < k else b[i] for i, j in combinations(range(k+2), 2)}
    return M, b, z

def change_axes(P, order, flip):
    """x_i = flip_i + (1-2 flip_i) t_i after reordering the old variables."""
    M, b0, z0 = P
    b = [b0[i] for i in order]
    z = {(i, j): z0[edge(order[i], order[j])] for i, j in combinations(range(len(b)), 2)}
    e = [1-2*x for x in flip]
    v = M-sum(x*w for x, w in zip(flip, b))+sum(w*flip[i]*flip[j] for (i, j), w in z.items())
    single = [e[i]*(b[i]-sum(z[edge(i, j)]*flip[j] for j in range(len(b)) if j != i))
              for i in range(len(b))]
    return v, single, {ij: e[ij[0]]*e[ij[1]]*w for ij, w in z.items()}


def test():
    s, q = 3, 5
    k = 3*s
    m = 6*s+2
    f = 3*m-1
    axes = tuple(range(k+2))
    sh = tuple(shift(b) for b in (s, s-1, f, f-1))
    E = prod((1 << a)-(1 << b) for a, b in sh)
    assert E % (s*(s-1)*f*(f-1)) == 0
    div_test(sh)
    all_pairs(s)
    cases = [
        (Counter(), True),
        (counts([((0, 3, 5), 11)]), True),
        (counts([((0, 3, 5), 11), ((2, 4, 6), 5)]), True),
        (counts([((0, 1, 5), 7), ((0, 1, 6), 2)]), True),
        (counts([(range(5), 1), ((5, 6), 1)]), True),  # Safe, outside triangle cone.
        (Counter({(4, 5): 1}), False),
        (Counter({(0, 1): -1, (2, 3): 2}), False),
        (Counter({(0, 1): -1}), False),
    ]
    readings = orientations = 0
    for data, safe in cases:
        smallM, h, z = orig = padded(s, data, E)
        assert expose(q, q, 0) == 0
        assert q*q*smallM-(2*q-1)*sum(h)+2*sum(z.values()) == 0
        losses = []
        for bits in product((0, 1), repeat=len(axes)):
            chosen = [i for i, x in enumerate(bits) if x]
            obs = smallM-sum(h[i] for i in chosen)+sum(z[e] for e in combinations(chosen, 2))
            ell = sum(bits[-2:])
            old = [i for i in chosen if i < k]
            assert obs == (g(ell)*smallM+(ell-1)*sum(h[i] for i in old)
                           + E*sum(data[e] for e in combinations(old, 2)))
            losses.append(obs)
            readings += 1
        assert (min(losses) >= 0) == safe
        if not safe:
            continue
        for reverse in (False, True):
            order = axes[::-1] if reverse else axes
            for flip in product((0, 1), repeat=len(axes)):
                w = change_axes(orig, order, flip)
                _, c, zz = w
                beta = [-2*c[i]+sum(v for ij, v in zz.items() if i in ij) for i in axes]
                fix = [int(b < 0) for b in beta]
                M, b, u = change_axes(w, axes, fix)
                assert (M, b, u) == change_axes(orig, order, [0]*len(axes))
                assert [(q-3)*x for x in b] == list(map(abs, beta))
                full = [i for i in axes if b[i] == M][:2]
                assert len(full) == 2
                remaining = [i for i in axes if i not in full]
                assert all(0 <= v-i <= 2 for i, v in enumerate(remaining))
                got = {ij: u[edge(remaining[ij[0]], remaining[ij[1]])]//E
                       for ij in combinations(range(k), 2)}
                assert padded(s, got, E) == change_axes((M, b, u), remaining+full, [0]*len(axes))
                orientations += 1
    print("signed cut identities", readings, "oriented recoveries", orientations)
    for a, p, n in product(range(4, 22), range(32), range(32)):
        val = expose(a, p, n)
        assert val >= 0 and (val == 0) == (p == a and n == 0)
    assert expose(3, 0, 4) < 0
    print("atom signs", 18*32**2, "and a size-three failure")


if __name__ == "__main__":
    test()
