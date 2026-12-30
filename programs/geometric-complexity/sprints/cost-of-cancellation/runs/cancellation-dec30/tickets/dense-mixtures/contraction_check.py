"""Test the corrected-score cut identity on integer data, including grid ties."""
from itertools import product
from random import Random


def subsets(n):
    return [tuple(i for i in range(n) if s >> i & 1) for s in range(1 << n)]


def check(x, b, c, unit, step, shift, rounds):
    p, q = len(b), len(c)
    xt = list(zip(*x))

    def cut(s, t):
        return sum(x[a][j] for a in s for j in t)-sum(b[a] for a in s)-sum(c[j] for j in t)

    cuts = [(cut(s, t), s, t) for s in subsets(p) for t in subsets(q)]
    opt = max(v for v, s, t in cuts)
    winners = [(s, t) for v, s, t in cuts if v == opt]

    def rank(z, k):
        return [min(k, max(0, (v+unit//2)//unit)) for v in z]

    def order(z):
        return sorted(range(len(z)), key=z.__getitem__)

    def errors(x, b, t, z):
        # Four times the error so all arithmetic is integral.
        return sum(max(0, 4*abs(v-(len(t)*unit+w-sum(row[j] for j in t)))
                       - abs(w-sum(row[j] for j in t)))
                   for row, w, v in zip(x, b, z))

    def progress(z, y):
        return [errors(x, b, t, z)+errors(xt, c, s, y) for s, t in winners]

    def new(x, b, z, y):
        pi = order(y)
        h = rank(z, len(y))
        return [w-sum(row[j]-unit for j in pi[:k]) for row, w, k in zip(x, b, h)]

    def fine(z):
        return [((v-shift)//step)*step+shift for v in z]

    def test(x, b, c, z, y):
        h, pi = rank(z, len(y)), order(y)
        d = [sum(row[j] for j in pi[:k])-w for row, k, w in zip(x, h, b)]
        e = [sum(row[j] for row, k in zip(x, h) if k < l)-c[j] for l, j in enumerate(pi, 1)]
        return max(sum(e[:l])+sum(v if k < l else max(v, 0) if k == l else 0
                                  for k, v in zip(h, d)) for l in range(len(y)+1))

    z, y = fine(b), fine(c)
    err = progress(z, y)
    for _ in range(rounds):
        z, y = fine(new(x, b, z, y)), fine(new(xt, c, y, z))
        now = progress(z, y)
        assert all(8*h <= g+32*(p+q)*step for g, h in zip(err, now))
        err = now
    assert all(4*e < unit for e in err)
    assert max(test(x, b, c, z, y), test(xt, c, b, y, z)) == opt
    return (1, len(winners), int(opt > 0))


def main():
    rng = Random(1061)
    totals = [0, 0, 0]
    unit = 2**18

    def record(x, b, c):
        n = 1+len(b)+len(c)
        for i, v in enumerate(check(x, b, c, unit, unit//(1024*n), rng.randrange(9),
                                    2*n.bit_length()+3)):
            totals[i] += v

    for signs in product((-1, 1), repeat=4):
        x = [[unit+v*unit//128 for v in row] for row in (signs[:2], signs[2:])]
        for bits in product((0, 1), repeat=4):
            flow = [[bits[2*a+j]*x[a][j] for j in range(2)] for a in range(2)]
            b = list(map(sum, flow))
            c = [sum(x[a][j]-flow[a][j] for a in range(2)) for j in range(2)]
            record(x, b, c)
            for a, j in product(range(2), repeat=2):
                bb, cc = list(b), list(c)
                transfer = min(b[a], unit//3)
                bb[a] -= transfer
                cc[j] += transfer
                record(x, bb, cc)
    for p, q in [(2, 4), (3, 3), (4, 5), (5, 4)]:
        for _ in range(500):
            x = [[unit+rng.randint(-unit//128, unit//128) for j in range(q)] for a in range(p)]
            b = [rng.randrange(sum(row)+1) for row in x]
            c = [rng.randrange(sum(row)+1) for row in zip(*x)]
            record(x, b, c)
    print("cut comparisons, maximizing cuts tracked, positive deficits", *totals)


if __name__ == "__main__":
    main()
